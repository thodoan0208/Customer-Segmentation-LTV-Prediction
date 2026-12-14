import pandas as pd, numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
def build_rfm(o,as_of_date='2026-01-01'):
 x=o.copy(); x.order_date=pd.to_datetime(x.order_date); r=x.groupby('customer_id').agg(last_order=('order_date','max'),frequency=('order_id','nunique'),monetary=('net_revenue_vnd','sum'),total_units=('quantity','sum')).reset_index(); r['recency_days']=(pd.Timestamp(as_of_date)-r.last_order).dt.days; return r[['customer_id','recency_days','frequency','monetary','total_units']]
def score_rfm(r):
 x=r.copy(); x['R_score']=pd.qcut(x.recency_days.rank(method='first'),5,labels=[5,4,3,2,1]).astype(int); x['F_score']=pd.qcut(x.frequency.rank(method='first'),5,labels=[1,2,3,4,5]).astype(int); x['M_score']=pd.qcut(x.monetary.rank(method='first'),5,labels=[1,2,3,4,5]).astype(int); x['RFM_score']=x[['R_score','F_score','M_score']].astype(str).agg(''.join,axis=1); return x
def segment_rfm(x):
 y=x.copy()
 def f(r):
  if r.R_score>=4 and r.F_score>=4 and r.M_score>=4:return 'Champions'
  if r.R_score>=3 and r.F_score>=4:return 'Loyal Customers'
  if r.R_score>=4 and r.F_score<=2:return 'New Customers'
  if r.R_score<=2 and r.F_score>=3:return 'At Risk'
  if r.R_score==1 and r.F_score<=2:return 'Lost Customers'
  return 'Potential Loyalists'
 y['segment']=y.apply(f,axis=1); return y
def kmeans_rfm(r,k=5):
 x=np.log1p(r[['recency_days','frequency','monetary']].clip(lower=0)); sc=StandardScaler(); z=sc.fit_transform(x); m=KMeans(n_clusters=k,n_init=10,random_state=42); return m.fit_predict(z),m,sc
