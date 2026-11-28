# MEO — Pre-class Triage

Track A · L3A · Đỗ Minh Hoàng (2A202603554), đội trưởng và thành viên duy nhất.

Một lab coach chọn ngày học; code tổng hợp và chọn KC ưu tiên, AI đề xuất hình thức ôn,
coach nhận bản nháp có số liệu và nguồn để duyệt.

## Chạy

Python 3.10 trở lên. Terminal 1 trên Windows:

```powershell
powershell -File scripts/start-model.ps1
```

Lần đầu tải runtime/model khoảng 500 MB. Terminal 2: chép `.env.example` thành `.env`
nếu chưa có, chạy `python run.py`, nhập `{"snapshot":"day05"}`.
Model thật: Qwen2.5-0.5B-Instruct-Q4_K_M tại `127.0.0.1:8765`, không cần API key.
Chọn `MODEL_PROVIDER=fake` chỉ để thử khung; không dùng lượt giả làm kết quả đánh giá.

## Đánh giá và chi phí

```powershell
python run.py check
python run.py eval --try
python run.py eval
python scripts/grade_runs.py eval/run-N.csv
python run.py score eval/run-N.csv
python run.py simulate --rate-from eval/run-2.csv
```

Thay `run-N.csv` bằng tên lượt mới do lệnh eval in ra. Không sửa kết quả lượt cũ.
24 câu: 12 thường, 10 khó, 2 từ chối; lượt 1 → 2: 6/24 → 6/24;
lượt bổ sung 3: 18/24 (75%), dưới chuẩn 80%. Đã mô phỏng 50 phiên thật, seed 42.

## Hồ sơ

[Canvas](canvas.md) · [Spec](spec.md) · [Bằng chứng](evidence/summary.md) ·
[Đánh giá](eval/README.md) · [Chi phí](cost/cost-estimate.md) ·
[Slide PDF](demo-slides.pdf) · [Video 30 giây](media/demo-30s.mp4) ·
[Video dự phòng](media/demo-backup.mp4) · [Reflection](reflection/do-minh-hoang.md).

Nguồn thật: aggregate data BTC và model local. Fixture, quy mô coach, tần suất và thời gian
impact là tự dựng/tự ước tính; chi tiết tại `data/DATA_CARD.md` và `spec.md`.
Dùng AI: `docs/ai-usage.md`. Trạng thái còn thiếu theo đề: `CHECKPOINTS.md`.

## Đóng gói

`python scripts/package_submission.py` tạo ZIP ở `dist/`, không chứa data BTC nguyên bản,
`.env` hoặc runtime. Nhánh nộp: `submission/meo-checkpoints`; link trong `docs/submission-links.md`.
