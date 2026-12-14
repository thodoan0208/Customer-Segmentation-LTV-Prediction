# Power BI dashboard specification
Model: DimDate, DimCustomer, DimProduct, DimChannel, DimCampaign; facts FactOrders (order grain), FactMarketingDaily (date × campaign), FactInventoryDaily (date × product). Single-direction dimension-to-fact relationships; never join raw facts directly. Add a dated CustomerSegment snapshot from Python.

## Page 1 — Customer 360 / RFM
Header slicers: segment, region, date range. KPI cards: customers, orders, revenue, AOV. Segment bar and donut; central R-score × F-score heatmap; right insight cards for Champions, At Risk and Lost Customers. This follows the supplied reference image.
## Page 2 — LTV & cohorts
Historical revenue/customer, repeat rate, AOV; signup cohort × order month heatmap; frequency vs monetary scatter. Do not label historical revenue as predicted LTV.
## Page 3 — Churn & retention
At-risk/lost counts and associated historical revenue; customer priority table; segment-treatment-owner-KPI matrix. Deploy predictive churn only after future-window labels and out-of-time validation.
## Page 4 — Marketing, products & inventory
Spend, CTR, attributed orders, cost per attributed order; campaign matrix; category/product revenue; latest inventory coverage. Add synthetic-data watermark and attribution caveat.
