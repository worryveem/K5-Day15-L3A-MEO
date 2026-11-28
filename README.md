# MEO — Pre-class Triage

Track A · L3A · bản chạy thử dành cho lab coach.

Một coach chọn ngày học; hệ thống tổng hợp tín hiệu khó của nội dung, gọi AI thật để
đề xuất hình thức ôn lại và xuất bản nháp có số liệu/nguồn, chờ coach duyệt.

**Trạng thái:** có code, bằng chứng data, 24 câu thử, 3 lượt đánh giá, mô phỏng 50 phiên,
PDF và video demo cục bộ. Đỗ Minh Hoàng (2A202603554) làm cá nhân theo yêu cầu;
ngoại lệ quy mô nhóm 3–5 chưa được BTC xác nhận. Chưa có người thứ hai chấm thử
hoặc biên nhận nộp form. Reflection soạn từ phiên làm việc cần học viên đọc/xác nhận.
Xem [CHECKPOINTS.md](CHECKPOINTS.md).
Mọi nội dung được thực hiện sau CP4; không khẳng định đã nộp/chốt đúng hạn.

## Chạy trên Windows

1. Python 3.10 trở lên. Ở terminal thứ nhất: `powershell -File scripts/start-model.ps1`.
   Lần đầu tải runtime llama.cpp và model Qwen khoảng 500 MB; không cần API key.
2. Terminal thứ hai: `Copy-Item .env.example .env` (chỉ khi chưa có `.env`).
3. `python run.py`, nhập `{"snapshot":"day05"}`. Để thoát: hai dòng trống.

Chỉ gọi model tại `127.0.0.1:8765`, không kết nối LMS/Discord hoặc gửi thông báo.
Nếu không bật model, lời gọi thật báo lỗi; không tự chuyển sang giả rồi báo thành công.

## Kiểm và đo

```powershell
python run.py check
python run.py eval --try
python run.py eval
python scripts/grade_runs.py eval/run-4.csv
python run.py score eval/run-4.csv
python run.py simulate --rate-from eval/run-3.csv
python -m unittest discover -s tests -v
python scripts/verify_submission.py
```

Tên run-4 chỉ đúng khi chưa có lượt mới hơn; dùng tên thực tế do lệnh eval in ra.
Không chấm đè hay sửa output/token của lượt cũ. `check` còn cảnh báo quy mô một người
so với yêu cầu nhóm 3–5; TEAMS.md giữ đúng thông tin Đỗ Minh Hoàng đã cung cấp.

## Kết quả thật

- 424/2.478 câu lần đầu sai (17,11%); 73/123 người có câu hợp lệ có ít nhất một câu sai.
- 24 câu thử: 12 thường, 10 khó, 2 từ chối; 12 câu dựa trên thống kê data thật.
- v1: 6/24 → v2: 6/24 → v3: 18/24. **Chưa đạt chuẩn 80%.**
- Qwen2.5-0.5B-Instruct-Q4_K_M chạy CPU, token đọc trực tiếp từ usage API.
- 50 phiên mô phỏng, seed 42; chưa phải nghiên cứu với người dùng hay kiểm định học tập.

## Tài liệu

[Canvas](canvas.md) · [Spec](spec.md) · [Bằng chứng](evidence/summary.md) ·
[Đánh giá](eval/README.md) · [Chi phí](cost/cost-estimate.md) ·
[Slide PDF](demo-slides.pdf) · [Kịch bản demo](slides/outline.md) · [Dùng AI](docs/ai-usage.md).

Repo đích đã cấu hình: https://github.com/worryveem/K5-Day15-L3A-MEO .
Gói nộp sạch được tạo bằng `python scripts/package_submission.py`, loại dữ liệu BTC nguyên bản,
runtime, `.env` và tài liệu đề. Không dùng `git add -A` trên bản đề gốc để đóng gói.

Kết luận hiện tại: **ITERATE**. Cần kiểm với coach xem việc này có cần AI hơn một quy tắc
đơn giản không; chưa có bằng chứng tiết kiệm thời gian hoặc cải thiện kết quả học.
