#!/usr/bin/env python3
"""
Bulk upsert a CSV or JSON file into one Supabase table over a direct Postgres
connection, printing only a short summary (no result sets, no generated SQL).

    py scripts/db_load.py TABLE FILE --key country,year_month            preview (rolled back)
    py scripts/db_load.py TABLE FILE --key country,year_month --apply    commit
    py scripts/db_load.py TABLE FILE --key country,year_month --offline  check the file only

FILE: .csv (header row; empty cell = NULL) or .json (list of objects, or
{"rows": [...]}). Only the columns present in the file are written. --key must
match a unique index of the table. Include every required (NOT NULL, no default)
column, even when only updating. Never deletes.

DATABASE_URL is read from the environment or .env.local (Supabase SESSION
pooler, port 5432). One-time role setup: scripts/db_loader_role.sql.
"""
import argparse
import csv
import json
import os
import re
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def quote(name):
    return '"' + name.replace('"', '""') + '"'


def read_rows(path):
    """-> (columns, list of tuples). Every row must have the same columns."""
    if path.suffix.lower() == ".csv":
        with open(path, encoding="utf-8-sig", newline="") as f:
            reader = csv.reader(f)
            columns = next(reader, [])
            rows = []
            for n, line in enumerate(reader, 2):
                if not line:
                    continue
                if len(line) != len(columns):
                    sys.exit(f"{path.name} line {n}: {len(line)} values for {len(columns)} columns")
                rows.append(tuple(v if v != "" else None for v in line))
    else:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
        data = data["rows"] if isinstance(data, dict) else data
        columns = list(data[0]) if data else []
        for n, obj in enumerate(data, 1):
            if set(obj) != set(columns):
                sys.exit(f"{path.name} row {n}: columns differ from row 1 "
                         f"({', '.join(sorted(set(obj) ^ set(columns)))})")
        rows = [tuple(obj[c] for c in columns) for obj in data]
    if not rows:
        sys.exit(f"{path.name}: no rows")
    if len(set(columns)) != len(columns):
        sys.exit(f"{path.name}: duplicate column names")
    return columns, rows


def check_keys(columns, rows, key):
    """Key columns exist, are never NULL and are unique inside the file."""
    missing = [k for k in key if k not in columns]
    if missing:
        sys.exit(f"--key column(s) not in the file: {', '.join(missing)}")
    at = [columns.index(k) for k in key]
    seen = {}
    for n, row in enumerate(rows, 1):
        k = tuple(str(row[i]) if row[i] is not None else None for i in at)
        if None in k:
            sys.exit(f"row {n}: NULL in a key column (NULL never matches, it would insert a duplicate)")
        if k in seen:
            sys.exit(f"rows {seen[k]} and {n} have the same key {k}")
        seen[k] = n


def totals(columns, rows, key):
    """Sum of each all-numeric, non-key column, to compare with the source."""
    out = {}
    for i, c in enumerate(columns):
        if c in key:
            continue
        values = [r[i] for r in rows if r[i] is not None]
        if not values or any(isinstance(v, (bool, list, dict)) for v in values):
            continue
        try:
            total = sum(Decimal(str(v)) for v in values)
        except InvalidOperation:
            continue
        if total.is_finite():
            out[c] = total
    return out


def upsert_sql(table, columns, key, types):
    """INSERT ... ON CONFLICT for execute_values. Identical rows are left untouched."""
    others = [c for c in columns if c not in key]
    sql = (f"INSERT INTO public.{quote(table)} AS t ({', '.join(map(quote, columns))}) VALUES %s "
           f"ON CONFLICT ({', '.join(map(quote, key))}) ")
    if others:
        def row(alias):  # json has no equality operator
            return ", ".join(f"{alias}.{quote(c)}" + ("::text" if types.get(c) == "json" else "")
                             for c in others)
        sql += ("DO UPDATE SET " + ", ".join(f"{quote(c)} = EXCLUDED.{quote(c)}" for c in others)
                + f" WHERE ROW({row('t')}) IS DISTINCT FROM ROW({row('EXCLUDED')})")
    else:
        sql += "DO NOTHING"
    return sql + " RETURNING (xmax = 0)"


def database_url():
    url = os.environ.get("DATABASE_URL")
    env = REPO_ROOT / ".env.local"
    if not url and env.exists():
        for line in env.read_text(encoding="utf-8-sig").splitlines():
            m = re.match(r"\s*(?:export\s+)?DATABASE_URL\s*=\s*(.*?)\s*$", line)
            if m:
                url = m.group(1).strip("\"'")
    if not url:
        sys.exit("DATABASE_URL is not set (environment or .env.local). See scripts/db_loader_role.sql.")
    return url


def scrub(text, url):
    """Error text without the password or the connection string."""
    text = text.replace(url, "<DATABASE_URL>")
    m = re.match(r"\w+://[^:/]+:(.*)@", url)
    if m and m.group(1):
        text = text.replace(m.group(1), "<password>")
    return text.strip()


def load(conn, a, columns, rows):
    from psycopg2.extras import Json, execute_values

    with conn.cursor() as cur:
        cur.execute("SET LOCAL statement_timeout = '10min'")
        cur.execute("SELECT column_name, udt_name FROM information_schema.columns "
                    "WHERE table_schema = 'public' AND table_name = %s", (a.table,))
        types = dict(cur.fetchall())
        if not types:
            sys.exit(f"table public.{a.table} not found (or no rights on it)")
        unknown = [c for c in columns if c not in types]
        if unknown:
            sys.exit(f"not columns of {a.table}: {', '.join(unknown)}")
        cur.execute(
            "SELECT array_agg(att.attname::text) FROM pg_index i "
            "JOIN pg_attribute att ON att.attrelid = i.indrelid AND att.attnum = ANY(i.indkey) "
            "WHERE i.indrelid = %s::regclass AND i.indisunique AND i.indpred IS NULL "
            "GROUP BY i.indexrelid", (f"public.{quote(a.table)}",))
        unique = [set(r[0]) for r in cur.fetchall()]
        if set(a.key) not in unique:
            sys.exit(f"--key is not a unique index of {a.table}. Available: "
                     + "; ".join(",".join(sorted(u)) for u in unique))

        rows = [tuple(Json(v) if v is not None and types[c] in ("json", "jsonb") and not isinstance(v, str) else v
                      for c, v in zip(columns, r)) for r in rows]
        count = f"SELECT count(*) FROM public.{quote(a.table)}"
        cur.execute(count)
        before = cur.fetchone()[0]
        result = execute_values(cur, upsert_sql(a.table, columns, a.key, types), rows,
                                page_size=a.batch, fetch=True)
        inserted = sum(1 for r in result if r[0])
        updated = len(result) - inserted
        cur.execute(count)
        after = cur.fetchone()[0]
        print(f"inserted {inserted:,} | updated {updated:,} | unchanged {len(rows) - len(result):,}")
        print(f"table rows {before:,} -> {after:,}")

        where = " AND ".join(f"{quote(k)} = %s" for k in a.key)
        picks = sorted({0, len(rows) // 2, len(rows) - 1})[:max(a.sample, 0)]
        for i in picks:
            cur.execute(f"SELECT {', '.join(map(quote, columns))} FROM public.{quote(a.table)} WHERE {where}",
                        [rows[i][columns.index(k)] for k in a.key])
            found = cur.fetchone()
            text = " | ".join(f"{c}={v}" for c, v in zip(columns, found)) if found else "NOT FOUND"
            print("  sample: " + (text if len(text) <= 300 else text[:297] + "..."))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("table")
    p.add_argument("file", type=Path)
    p.add_argument("--key", required=True, type=lambda s: [c.strip() for c in s.split(",") if c.strip()])
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true", help="commit (default: run, report, roll back)")
    mode.add_argument("--offline", action="store_true", help="check the file without connecting")
    p.add_argument("--batch", type=int, default=1000)
    p.add_argument("--sample", type=int, default=3)
    a = p.parse_args(argv)

    columns, rows = read_rows(a.file)
    check_keys(columns, rows, a.key)
    print(f"{a.file.name}: {len(rows):,} rows, {len(columns)} columns -> public.{a.table}")
    sums = totals(columns, rows, a.key)
    if sums:
        print("file totals: " + ", ".join(f"{c}={v:,}" for c, v in sums.items()))
    if a.offline:
        print("offline check only, nothing sent")
        return

    import psycopg2
    url = database_url()
    extra = {} if "sslmode=" in url else {"sslmode": "require"}
    conn = None
    try:
        conn = psycopg2.connect(url, connect_timeout=20, **extra)
        load(conn, a, columns, rows)
        if a.apply:
            conn.commit()
            print("COMMITTED")
        else:
            conn.rollback()
            print("PREVIEW: rolled back, nothing changed (add --apply to commit)")
    except psycopg2.Error as e:
        sys.exit("database error, nothing committed: " + scrub(str(e), url))
    finally:
        if conn is not None:
            conn.close()


if __name__ == "__main__":
    main()
