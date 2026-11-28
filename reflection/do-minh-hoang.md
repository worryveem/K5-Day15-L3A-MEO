# Reflection — Đỗ Minh Hoàng — 2A202603554

## 1. Vai trò và phần mình làm

Tôi là đội trưởng và thành viên duy nhất của MEO, lớp L3A.
Tôi cung cấp yêu cầu, thông tin thành viên và repo; giao Codex hỗ trợ chọn track và triển khai.
Bài gồm prototype, bằng chứng, đánh giá và tài liệu trong nhánh `submission/meo-checkpoints`, commit nền `a58b7e1`.
Phạm vi hỗ trợ AI được ghi tại `docs/ai-usage.md`; tôi chịu trách nhiệm giải thích bài khi demo.

## 2. AI hỗ trợ thế nào

Codex hỗ trợ khai thác data, code, bộ thử, báo cáo và slide/video.
Qwen chạy thật trong prototype; code tính tỷ lệ và gắn nguồn để tránh dùng số model tự tạo.
Lượt 1 và 2 đều đạt 6/24; sau khi giao phần xếp hạng số học cho code, lượt 3 đạt 18/24.
Kết quả từng lượt được giữ tại `eval/run-*.csv` và `traces/`, không sửa câu thử để khớp output.

## 3. Một câu thử trượt và bài học

T03: input `{"snapshot":"day03"}`. Lượt 3 chọn đúng KC `react_reasoning_acting_pattern`, 9/18 người có câu sai (50%).
Policy yêu cầu `reteach`, nhưng model trả `monitor`; câu này được chấm trượt trong `eval/run-3.csv`.
Bài học từ lỗi này là JSON đúng và nguồn đúng vẫn chưa bảo đảm quyết định đúng.
Kết quả 75% còn dưới chuẩn 80%, nên giữ bước coach duyệt và kết luận tiếp tục cải tiến.
