PRAGMA foreign_keys=ON;
CREATE TABLE dim_date(date_key INTEGER PRIMARY KEY,calendar_date TEXT UNIQUE,year INTEGER,month INTEGER,day_of_week INTEGER);
CREATE TABLE dim_customer(customer_key INTEGER PRIMARY KEY,customer_id TEXT UNIQUE,signup_date TEXT,region TEXT,preferred_channel TEXT);
CREATE TABLE dim_product(product_key INTEGER PRIMARY KEY,product_id TEXT UNIQUE,product_name TEXT,category TEXT,list_price_vnd REAL);
CREATE TABLE dim_channel(channel_key INTEGER PRIMARY KEY,channel_name TEXT UNIQUE);
CREATE TABLE dim_campaign(campaign_key INTEGER PRIMARY KEY,campaign_name TEXT,channel_key INTEGER REFERENCES dim_channel(channel_key),UNIQUE(campaign_name,channel_key));
CREATE TABLE fact_orders(order_id TEXT PRIMARY KEY,date_key INTEGER REFERENCES dim_date(date_key),customer_key INTEGER REFERENCES dim_customer(customer_key),product_key INTEGER REFERENCES dim_product(product_key),quantity INTEGER,returned_units INTEGER,discount_rate REAL,net_revenue_vnd REAL,marketing_channel TEXT);
CREATE TABLE fact_marketing_daily(date_key INTEGER REFERENCES dim_date(date_key),campaign_key INTEGER REFERENCES dim_campaign(campaign_key),ad_spend_vnd REAL,impressions INTEGER,clicks INTEGER,attributed_orders INTEGER,PRIMARY KEY(date_key,campaign_key));
CREATE TABLE fact_inventory_daily(date_key INTEGER REFERENCES dim_date(date_key),product_key INTEGER REFERENCES dim_product(product_key),on_hand_units INTEGER,reserved_units INTEGER,PRIMARY KEY(date_key,product_key));
