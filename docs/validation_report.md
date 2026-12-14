# Validation report
- Synthetic customers: 1,600; orders: 7,871; marketing rows: 8,768; inventory snapshots: 6,576.
- Quality-check exit code: 0
```
PASS: unique customer IDs
PASS: unique order IDs
PASS: valid customer FK
PASS: nonnegative revenue
PASS: returns <= quantity
PASS: discount range
PASS: unique marketing grain
PASS: unique inventory grain
Rows: 1600 7871 8768 6576
```
- Pytest exit code: 0
```
...                                                                      [100%]
3 passed in 0.89s
```
- SQLite schema and 4 analytical queries executed successfully against a minimal fixture.
- Notebook JSON validated; notebooks not run in hosted Colab. DAX not executed in Power BI Desktop. SQL validation applies to SQLite only.
- All data and results are synthetic; no real business outcomes are claimed.
