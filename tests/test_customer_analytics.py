import sys
from pathlib import Path
import pandas as pd
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from customer_analytics import build_rfm,score_rfm,segment_rfm,kmeans_rfm
def sample():
 return pd.DataFrame([('1','A','2025-10-01',100,1),('2','A','2025-12-01',200,2),('3','B','2025-08-01',50,1),('4','C','2025-11-01',75,1),('5','D','2025-09-01',80,1),('6','E','2025-07-01',90,1),('7','F','2025-06-01',120,1),('8','G','2025-05-01',130,1),('9','H','2025-04-01',140,1),('10','I','2025-03-01',150,1)],columns=['order_id','customer_id','order_date','net_revenue_vnd','quantity'])
def test_rfm():
 r=build_rfm(sample(),'2026-01-01'); assert len(r)==9 and r.loc[r.customer_id=='A','frequency'].iloc[0]==2
def test_segment():
 s=segment_rfm(score_rfm(build_rfm(sample(),'2026-01-01'))); assert s.segment.notna().all()
def test_kmeans():
 assert len(kmeans_rfm(build_rfm(sample(),'2026-01-01'),3)[0])==9
