"""Mitsubishi Motors: company quarters, US + Canada -> months estimated inside the quarter (real month-to-month market).
Add a quarter: append the numbers, rerun, then update.py Mitsubishi --apply.
US: media.mitsubishicars.com quarterly releases (opens in a browser only). Canada: mitsubishi-motors-pr.ca quarterly releases."""
import sys
sys.path[:0]=['.scratch/brand_gaps','scripts/brand_months']
import hv
from premium_quarters import split,W,C
US={'Mitsubishi':{2021:(28231,25146,23799,24861),2022:(26400,21872,16782,20756),2023:(20935,24603,22196,19608),2024:(28406,22727,31589,27125),2025:(31635,22116,19646,21355),2026:(26884,23127,18543)}}
CA={'Mitsubishi':{2021:(4883,7289,5967,5505),2022:(6693,5854,3628,5926),2023:(7464,10409,9282,8553),2024:(8921,9318,11454,9228),2025:(8164,10736,9899,8536),2026:(8761,9398,9512)}}
if __name__=='__main__':
    n='quarters only are published; months are an estimate: the published quarter shared by the month-to-month size of the whole market'
    hv.save('United States','plestmitsubishi','Mitsubishi Motors North America quarterly releases','https://media.mitsubishicars.com/',n,split(US,W))
    hv.save('Canada','plestmitsubishi','Mitsubishi Motor Sales of Canada quarterly releases','https://www.mitsubishi-motors-pr.ca/',n,split(CA,C))
