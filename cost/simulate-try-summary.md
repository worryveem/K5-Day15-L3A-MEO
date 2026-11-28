# Tóm tắt mô phỏng simulate-try@20261128-164123

Do `python run.py simulate` sinh ra — không sửa tay. Chép bảng sang `cost/cost-estimate.md`.

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| coach_it_buoi | 5 | 1 | 194 | 10 | 1.0 | 2.0 |
| coach_thuong_xuyen | 4 | 1 | 194 | 10 | 1.0 | 2.0 |
| day_lead | 1 | 1 | 194 | 10 | 1.0 | 2.0 |

Tỉ lệ đạt dùng để tính: 18/24 (75%) — lượt run-3@20261128-164112

- Tự chọn: lượt run-N mới nhất đã chấm xong, chạy bằng đúng model đang đo (run-3.csv). Muốn dùng lượt khác (vd lượt 2): thêm `--rate-from eval/run-2.csv`.

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (2 người) | Chi phí / tháng — cơ sở (8 người) | Chi phí / tháng — cao (16 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct-Q4_K_M (vào 0 · ra 0 $/1M) | $0 | $0 | $0 | $0 | $0 | $0 | $0 |
| gpt-5.4-nano (vào 0.2 · ra 1.25 $/1M) | $0.000052 | $0.000069 | $0.000069 | $0.00078 | $0.0031 | $0.0063 | $0.00039 |
| gpt-5.4-mini (vào 0.75 · ra 4.5 $/1M) | $0.00019 | $0.00026 | $0.00026 | $0.0029 | $0.0116 | $0.0233 | $0.0015 |

- Chi phí / task thành công = chi phí / phiên ÷ tỉ lệ đạt. Chi phí / câu hỏi đạt = chi phí / phiên ÷ số lượt hỏi trung bình mỗi phiên (1.0) ÷ tỉ lệ đạt — tỉ lệ đạt đo theo từng câu thử.
- Token đo trên model: Qwen2.5-0.5B-Instruct-Q4_K_M. Giá tính theo từng model trong bảng — model khác bộ tách token thì số token thật có thể lệch; ghi rõ "đo trên model X, tính giá model Y" trong cost/cost-estimate.md.
- Phiên lỗi (không tính vào trung bình): 0/10.
