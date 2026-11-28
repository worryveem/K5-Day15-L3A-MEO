# Data card — MEO Pre-class Triage

## Dữ liệu thật

Phiên bản aggregate: 28/11/2026; tạo bằng `scripts/mine_evidence.py`.

BTC pre-class, 05/11–25/11/2026: answers 3.776 dòng, events 107.709 dòng, learners 721 dòng.
Không có câu chữ học viên. Chỉ dùng câu trả lời đầu có nhãn đúng/sai và lesson/KC.
2.478 câu đủ điều kiện, 123 người; không coi ô trống là sai.
Xuất 12 file data/snapshots/dayNN.json chứa tổng hợp theo 105 KC, chỉ n>=5.
Các nhóm ngày có thể dùng cùng người; không coi các nhóm độc lập.

Mỗi candidate gồm kc_code,n,wrong,rate,answer_rows,source. `wrong` là số người có ít nhất một
câu sai, `n` là số người có câu hợp lệ trong KC. Code tính lại rate từ wrong/n, không tin field rate.
Không có id cá nhân trong snapshot. Năm ví dụ cột gốc ở evidence/examples.csv đã bỏ hv.
Data gốc không đóng gói, không gửi lên model: model local chỉ nhận aggregate phần trăm.
Checksum nguồn: evidence/stats.json; cách đếm: evidence/protocol.md, scripts/mine_evidence.py.

## Dữ liệu dựng để thử

8 fixture số nhỏ, không có người thật; đặc tả tường minh trong scripts/create_benchmark.py,
seed=42 (fixture hiện là hằng số, không cần random). Phủ khác mẫu số, hòa tỷ lệ/đếm/tên,
ngưỡng 20%/40%, mẫu n<5 và số sai lớn hơn số người.
Các fixture này không phải bằng chứng pain.
Kiểm: script tạo expected và `python run.py check`; chưa có người kiểm tay độc lập,
số dòng được người thứ hai kiểm tay: 0.

## Benchmark

24 câu: 12 truy vấn vào aggregate thật (source=data_that; câu nhập do nhóm viết),
10 ca khó tự viết, 2 ca từ chối tự viết. Không có câu nói thật của người dùng.
6 cột cố định; expected dựa policy triage, không phải nhãn chuyên gia sư phạm.
Benchmark/metric đã khóa SHA-256 trước lượt eval thứ nhất, nhưng sau hạn CP2.
Giới hạn: chưa kiểm hiệu quả học tập hoặc độ hữu ích cho coach.
