# Đào data — cách đếm và kết quả

## 1. Cách đếm

Data BTC pre-class từ 05/11 đến 25/11/2026: `answers.csv`, `events.csv`, `learners.csv`.
Đã xem schema, từ điển cột và mẫu trước khi viết `evidence/protocol.md`.
Script tái lập: `python scripts/mine_evidence.py --data-dir PATH_TO_BTC_PRECLASS`.

Giữ `lan_thu=1`, `was_correct` thuộc `True/False`, có `lesson_id` và `kc_code`.
Mẫu số tỷ lệ câu sai là số câu đủ điều kiện, không phải số người hay toàn bộ tài khoản.
Theo KC: `n` là số người khác nhau có câu hợp lệ; `wrong` là số người có ít nhất một câu sai.
Không cộng số người qua nhiều KC; không coi ô trống là sai.

## 2. Kết quả

| Đếm gì | x/N | % |
|---|---:|---:|
| Câu lần đầu sai | 424/2.478 | 17,11% |
| Người có ít nhất một câu sai | 73/123 | 59,35% |
| Người có hoạt động | 436/721 | 60,47% |

Có 18 lần làm lại thuộc 9 người; 1.260 lượt chat nhưng không có câu chữ.
105 KC đủ mẫu `n>=5`, thuộc 12 ngày, được xuất thành snapshot tổng hợp.

## 3. Năm ví dụ nguyên văn

Các dòng A00012, A00027, A00031, A00049, A00052: xem bảng cột gốc tại
`evidence/summary.md` và `evidence/examples.csv`; đã bỏ mã học viên.

## 4. Giới hạn

Data thể hiện hành vi, không giải thích nguyên nhân. Không có nội dung câu trả lời/chat,
không đo được thời gian coach mất và không suy rộng tỷ lệ mẫu ra toàn khoá.
Chưa phỏng vấn hoặc khảo sát để kiểm lại. Gói nộp chỉ giữ aggregate, 5 ví dụ và checksum;
người chạy lại script cần có bộ data BTC.
