# Tóm tắt mô phỏng simulate-1@20261128-164125

Do `python run.py simulate` sinh ra — không sửa tay. Chép bảng sang `cost/cost-estimate.md`.

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| coach_it_buoi | 22 | 1 | 194 | 11 | 1.0 | 2.0 |
| coach_thuong_xuyen | 19 | 1 | 174 | 9 | 0.9 | 1.9 |
| day_lead | 9 | 1 | 129 | 7 | 0.7 | 1.9 |

Tỉ lệ đạt dùng để tính: 18/24 (75%) — lượt run-3@20261128-164112

- Tỉ lệ đạt lấy từ lượt nhóm chọn: eval/run-3.csv (--rate-from).

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (2 người) | Chi phí / tháng — cơ sở (8 người) | Chi phí / tháng — cao (16 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct-Q4_K_M (vào 0 · ra 0 $/1M) | $0 | $0 | $0 | $0 | $0 | $0 | $0 |
| gpt-5.4-nano (vào 0.2 · ra 1.25 $/1M) | $0.000047 | $0.000062 | $0.000062 | $0.00065 | $0.0026 | $0.0052 | $0.00033 |
| gpt-5.4-mini (vào 0.75 · ra 4.5 $/1M) | $0.00017 | $0.00023 | $0.00023 | $0.0024 | $0.0097 | $0.0193 | $0.0012 |

- Chi phí / task thành công = chi phí / phiên ÷ tỉ lệ đạt. Chi phí / câu hỏi đạt = chi phí / phiên ÷ số lượt hỏi trung bình mỗi phiên (1.0) ÷ tỉ lệ đạt — tỉ lệ đạt đo theo từng câu thử.
- Token đo trên model: Qwen2.5-0.5B-Instruct-Q4_K_M. Giá tính theo từng model trong bảng — model khác bộ tách token thì số token thật có thể lệch; ghi rõ "đo trên model X, tính giá model Y" trong cost/cost-estimate.md.
- Phiên lỗi (không tính vào trung bình): 0/50.
