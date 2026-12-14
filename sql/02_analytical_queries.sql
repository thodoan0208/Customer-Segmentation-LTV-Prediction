-- 1 RFM
SELECT c.customer_id,CAST(julianday('2025-12-31')-julianday(MAX(d.calendar_date)) AS INTEGER) recency_days,COUNT(DISTINCT o.order_id) frequency,SUM(o.net_revenue_vnd) monetary_vnd FROM fact_orders o JOIN dim_customer c USING(customer_key) JOIN dim_date d USING(date_key) GROUP BY c.customer_id;
-- 2 Channel performance - attributed orders are not incremental
SELECT ch.channel_name,SUM(m.ad_spend_vnd) spend,SUM(m.clicks) clicks,SUM(m.attributed_orders) attributed_orders,1.0*SUM(m.clicks)/NULLIF(SUM(m.impressions),0) ctr,1.0*SUM(m.ad_spend_vnd)/NULLIF(SUM(m.attributed_orders),0) cost_per_attributed_order FROM fact_marketing_daily m JOIN dim_campaign cp USING(campaign_key) JOIN dim_channel ch USING(channel_key) GROUP BY ch.channel_name;
-- 3 Product performance
SELECT p.product_id,p.category,SUM(o.quantity-o.returned_units) net_units,SUM(o.net_revenue_vnd) revenue FROM fact_orders o JOIN dim_product p USING(product_key) GROUP BY p.product_id,p.category;
-- 4 Cohort revenue
SELECT strftime('%Y-%m',c.signup_date) cohort,strftime('%Y-%m',d.calendar_date) order_month,COUNT(DISTINCT c.customer_key) customers,SUM(o.net_revenue_vnd) revenue FROM fact_orders o JOIN dim_customer c USING(customer_key) JOIN dim_date d USING(date_key) GROUP BY cohort,order_month;
