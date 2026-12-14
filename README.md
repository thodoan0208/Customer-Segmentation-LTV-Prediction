# Project 04 — Customer Segmentation & LTV Prediction

> **Synthetic data notice:** all records are generated for portfolio demonstration and do not represent real customers, revenue, campaigns or business outcomes.

End-to-end Marketing Data Analyst portfolio: RFM, lifecycle segmentation, K-means exploration, historical customer value, churn-risk framing, multi-channel advertising, products, inventory, SQL star schema and Power BI.

## Contents
- Synthetic customer, order, multi-channel marketing and inventory CSVs.
- SQLite-compatible star schema and four analytical query patterns.
- Google Colab notebooks for RFM and clustering/value/churn.
- Reusable Python module, data-quality script and pytest tests.
- DAX measures, dashboard specification, business case, KPI definitions, recommendations, architecture and Vietnamese learning guide.

## Quick start
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python scripts/run_quality_checks.py
pytest -q
```
Upload CSVs from `data/raw/` to Colab and run notebooks in order. SQL is SQLite-compatible reference SQL; adapt date functions/types for another warehouse.

## Method and caveats
RFM uses an explicit analysis date; rank quintiles; rule-based segments include Champions, Loyal Customers, New Customers, At Risk, Lost Customers and Potential Loyalists. K-means is exploratory; profile and test stability before assigning meaning. Historical revenue/customer is not predictive CLV. A credible CLV model needs future contribution margin, retention/survival, horizon and discount rate. Churn requires point-in-time snapshots and future-window labels; contemporaneous recency must not leak into a label derived from recency. Platform-attributed orders are not incremental conversions.

## Model grain
`FactOrders`: order line; `FactMarketingDaily`: date × campaign; `FactInventoryDaily`: date × product. Use shared dimensions and never join raw facts directly. SQL segment contribution query can be extended with a `CustomerSegment` snapshot mapping produced by Python.

## Limitations
Synthetic data only; simplified one-product order lines; inventory is a snapshot, not ledger; no gross margin, contact costs, true touchpoints or consent data; no validated predictive CLV/churn model; SQL tested with SQLite only; DAX not run in Power BI Desktop; Colab notebooks generated but not executed in hosted Colab.

## Interview narrative
“I translated transaction data into RFM profiles, lifecycle segments and retention priorities, explored unsupervised clustering, and connected customer behavior to marketing, product and inventory reporting through a star schema and dashboard design. I separated historical customer value from predictive CLV and documented the temporal validation needed for churn prediction. All data is synthetic, so the project demonstrates analytical process rather than claimed commercial impact.”
