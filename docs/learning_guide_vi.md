# Hướng dẫn học từng bước (Tiếng Việt)
1. Đọc business case và xác định observation window, analysis date.
2. Đọc data dictionary; nắm grain customer/order/campaign/inventory.
3. Chạy `python scripts/run_quality_checks.py` và `pytest -q`.
4. Chạy SQL star schema, nạp dimension/fact; giải thích khóa và grain.
5. Chạy RFM: Recency, Frequency, Monetary; hiểu R score đảo chiều.
6. Phân tích quy mô, doanh thu và hành vi từng segment; đề xuất hành động.
7. Chạy K-means: log transform, scaling, chọn K và profile cluster.
8. Phân biệt historical customer value với predictive CLV; cần margin, retention, discount rate.
9. Với churn, tạo snapshot tại T và label mua/không mua trong T+1 đến T+90; chia train/test theo thời gian.
10. Dựng 4 trang Power BI theo dashboard spec, tránh fan-out khi join facts.
11. Thiết kế holdout để đo incremental retained customers và contribution margin.
12. Trình bày project bằng tiếng Anh: problem → data → method → validation → actions → limitations.
