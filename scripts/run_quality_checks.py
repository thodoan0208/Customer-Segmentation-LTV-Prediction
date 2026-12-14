from pathlib import Path
import pandas as pd
R=Path(__file__).resolve().parents[1]; c=pd.read_csv(R/'data/raw/synthetic_customers.csv'); o=pd.read_csv(R/'data/raw/synthetic_orders.csv'); a=pd.read_csv(R/'data/raw/synthetic_marketing_daily.csv'); i=pd.read_csv(R/'data/raw/synthetic_inventory_daily.csv')
checks={'unique customer IDs':not c.customer_id.duplicated().any(),'unique order IDs':not o.order_id.duplicated().any(),'valid customer FK':o.customer_id.isin(c.customer_id).all(),'nonnegative revenue':(o.net_revenue_vnd>=0).all(),'returns <= quantity':(o.returned_units<=o.quantity).all(),'discount range':o.discount_rate.between(0,1).all(),'unique marketing grain':not a.duplicated(['date','channel','campaign']).any(),'unique inventory grain':not i.duplicated(['snapshot_date','product_id']).any()}
for k,v in checks.items(): print(('PASS' if v else 'FAIL')+': '+k)
if not all(checks.values()): raise SystemExit(1)
print('Rows:',len(c),len(o),len(a),len(i))
