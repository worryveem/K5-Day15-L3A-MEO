# Protocol khai thác bằng chứng

Ngày thực hiện: 28/11/2026 (UTC+7). Đây là phân tích bổ sung sau hạn CP2,
không phải bằng chứng đã đăng ký/chốt đúng hạn. Đã xem schema và thống kê
thăm dò nguồn/was_correct trước khi viết protocol này.

Giả thuyết: có các cụm kiến thức mà nhiều học viên trả lời sai ở lần đầu;
lab coach cần một bản tổng hợp có nguồn để ưu tiên nội dung ôn lại.
Dữ liệu chỉ chứng minh dấu hiệu khó ở nội dung, chưa chứng minh thời gian
coach đang mất hoặc hiệu quả của can thiệp.

1. Đọc answers.csv; chỉ giữ lan_thu=1, was_correct thuộc True/False,
   lesson_id và kc_code không trống. Không coi ô trống là sai.
2. Giữ từng answer id như một quan sát; báo số câu và số người riêng.
   Các câu trong cùng KC có thể đến từ nhiều ref; không gọi chúng là
   các quan sát độc lập hay coi số câu là số người.
3. Với từng lesson/KC: n là số người khác nhau có câu hợp lệ; wrong là số
   người có ít nhất một câu sai trong KC đó; tỷ lệ wrong/n là tín hiệu
   cần xem lại, không phải xác suất sai một câu hay chẩn đoán cá nhân.
4. Với từng ngày: chỉ xuất cụm n>=5; không xuất mã học viên.
5. Đếm ba hướng bằng cùng dataset: khó lần đầu, làm lại, tương tác chat
   không có nội dung để kiểm chứng. Giữ cả kết quả không ủng hộ giả thuyết.
6. Lấy đúng 5 ví dụ có was_correct=False theo thứ tự id, chỉ trích các
   cột id, nguon, kc_code, lan_thu, was_correct. Không suy diễn lời học viên.
7. Không suy rộng mẫu quan sát ra toàn bộ 721 tài khoản; không suy ra
   nguyên nhân, mức hài lòng hoặc tác động học tập từ tỷ lệ này.
