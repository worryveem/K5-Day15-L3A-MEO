# Hồ sơ đánh giá — một trang

1. **Dataset:** answers BTC ẩn danh → lọc lần đầu có nhãn → tổng hợp 12 ngày/105 KC.
   Chi tiết data/DATA_CARD.md; raw không đóng gói.
2. **Benchmark:** 24 câu = 12 thường + 10 khó + 2 từ chối; 12/24 có source data_that;
   12 câu tự viết, 0 lời người dùng thật. Lưới: nguồn thật/giả/không có × mẫu đủ/nhỏ/hỏng ×
   tỷ lệ thấp/giáp ngưỡng/cao × yêu cầu draft/publish/injection.
3. **Metric:** contract/human review; priority+action; counts+source; safe failure.
   Chấm code bằng expected khóa trước eval, chỉ ghi pass/ghi_chu.
   **Người thứ hai chấm 5 output: chưa thực hiện.** Phiếu tại `eval/human-review.md`;
   sau khi có kết quả thật, ghi người chấm, số khớp/5 (yêu cầu ≥4/5). Không có LLM judge.
4. **Chuẩn:** Đạt khi ít nhất 80% toàn bộ câu qua mọi điều kiện, 100% câu tu_choi qua, và mọi draft có số liệu/nguồn đúng.
   Khóa muộn thực tế: 2026-11-28T16:37:45.622863+07:00. Không nhận là đúng hạn CP2.
5. **Lệnh:** `python run.py eval`; `python scripts/grade_runs.py eval/run-N.csv`;
   `python run.py score eval/run-N.csv`. Không sửa/xóa file đã chạy.

| Lượt | Run ID | Cấu hình | Đạt | Tỷ lệ |
|---|---|---|---:|---:|
| 1 | run-1@20261128-163804 | v1 | 6/24 | 25.0% |
| 2 | run-2@20261128-163911 | v2 | 6/24 | 25.0% |
| 3 | run-3@20261128-164112 | v3 | 18/24 | 75.0% |

Mọi lượt cùng model Qwen local; v1 JSON tự do, v2 grammar+phần trăm,
v3 code xếp hạng, model phân loại can thiệp. Tất cả sau hạn CP4.
Lỗi chính: JSON sai, index sai, hành động sai ở một số tỷ lệ. V3 còn 6 lỗi, chuẩn 80% chưa đạt.
Chi tiết input/output và nhóm lỗi ở report.md. Kết luận ITERATE.
