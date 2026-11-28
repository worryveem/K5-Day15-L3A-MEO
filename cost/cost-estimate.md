# Chi phí khi dùng thật

Thực đo: **50 phiên**, seed 42, Qwen2.5-0.5B-Instruct-Q4_K_M local, cấu hình v3.
Không cần API key. Các phiên bị chặn bởi code vẫn giữ trong file, không ép gọi AI để tăng token.
Trung bình latency phiên: 0.2143 giây. Có 45/50 phiên gọi model;
không lỗi kỹ thuật. Token từ usage; log tại traces/simulate-1.jsonl.

## Persona và quy mô

3 vai coach ít buổi/thường xuyên/day lead; share 0,5/0,3/0,2;
tần suất 4/8/16 lượt/tháng. Trung bình 7,6 lượt/coach/tháng.
Quy mô thấp/cơ sở/cao = 2/8/16 coach, **tất cả là tự ước tính, chưa có roster/phỏng vấn**.
721 học viên không phải 721 người dùng coach. Chưa thể gọi quy mô này là đã xác thực.

## Cách tính và giới hạn

Chi phí phiên = (token vào × giá vào + token ra × giá ra)/1.000.000.
Chi phí/task đạt = chi phí phiên / 0.75, theo lượt cuối run-3, cùng model/cấu hình.
Lượt 2 chỉ đạt 25%; nếu dùng đúng mốc lượt 2 thì chi phí/task trong bảng proxy cần nhân 3.
Lượt 3 là bổ sung sau CP4; không đổi tên thành lượt 2 và không dùng để nhận điểm R5 CP4.

Bảng dưới do khung sinh. **Giá model cloud chỉ là phép thay đơn giá trên token Qwen và
giả định cùng tỷ lệ đạt. Chưa chạy GPT-5.4 nano/mini; chưa biết token, reasoning token,
latency hoặc tỷ lệ đạt của chúng. Không được gọi đây là chi phí thực đo của model cloud.**
Chỉ số thành công benchmark gồm cả từ chối an toàn; không đồng nhất với chất lượng draft
trong sản xuất. Cần đo riêng theo persona và tỷ lệ draft được coach chấp nhận trước triển khai.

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


## Chi phí ngoài API token

Local không có hóa đơn token nhưng có điện, máy, thời gian duyệt. Giả sử 65W khi chạy và
3.000 VND/kWh (cả hai **tự ước tính**, không phải đo điện/giá điện đã xác minh):
điện/phiên = 0,065 × 0.2143/3.600 × 3.000 = 0.0116 VND.
Chưa gồm tải model, idle, khấu hao máy hay hosting; không kết luận tổng chi phí bằng 0.

Giả định coach mất 10 phút để tổng hợp thủ công, 2 phút để kiểm bản nháp (**chưa đo**):
giá trị tiết kiệm tối đa 8 phút/lượt × 7,6 = 60,8 phút/coach/tháng.
Kịch bản cơ sở 8 coach: 486,4 phút/tháng tiềm năng; còn phụ thuộc sửa 6/24 lỗi model.
Giả thuyết impact thô ở spec là 640 phút/tháng trước khi trừ thời gian duyệt.
Không đổi phút thành tiền khi chưa biết đơn giá công và lợi ích thực.

Kết luận **ITERATE**: giá token nhỏ không bù được quyết định sai. Ưu tiên kiểm pain với coach,
đo thời gian và so rule baseline; chưa khẳng định ROI hay chất lượng khi dùng thật.
