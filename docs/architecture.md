# Architecture
```mermaid
flowchart LR
 A[Synthetic customers and orders] --> B[Python quality and feature engineering]
 C[Synthetic advertising] --> B
 D[Synthetic inventory] --> B
 B --> E[RFM and business-rule segments]
 B --> F[K-means exploration]
 B --> G[Historical value and churn-risk framing]
 E --> H[SQL star schema and Power BI]
 F --> H
 G --> H
 H --> I[Customer 360, LTV, retention and marketing dashboards]
 I --> J[CRM and commercial decisions]
```
Production needs privacy controls, point-in-time features, model versioning, monitoring and controlled experiments.
