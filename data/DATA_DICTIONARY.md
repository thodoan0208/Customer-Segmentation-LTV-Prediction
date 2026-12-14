# Data dictionary
All records are synthetic, not real customer/company results. Currency is VND.
- customers: one row/customer; signup date, region, preferred channel.
- orders: one row/order-product line; date, customer, product, quantity, discount, returns, net revenue.
- marketing: date × channel × campaign; spend, impressions, clicks, attributed orders (not incremental).
- inventory: date × product stock snapshot; on-hand/reserved, not a movement ledger.
