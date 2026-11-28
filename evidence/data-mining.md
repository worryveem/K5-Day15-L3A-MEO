# Cách khai thác và tái lập

Đọc README, dictionary cột và mẫu trước khi đếm; có thống kê thăm dò trước protocol.
Sau đó thực hiện đúng protocol.md với scripts/mine_evidence.py. Không thay cách lọc để số đẹp hơn.

Một dòng answers là một lần trả lời, không phải một người. Giữ first attempt có nhãn đúng/sai
và lesson/KC, bỏ ô trống khỏi mẫu số. Khi gom KC: n đếm người khác nhau, wrong đếm người
có ít nhất một câu sai; không cộng wrong của nhiều KC để suy ra số người toàn bộ.

105 KC đủ mẫu, thuộc 12 ngày có dữ liệu phù hợp, được xuất thành 12 snapshot tổng hợp.
Không có Day12 trong các snapshot đủ điều kiện; đây là thiếu dữ liệu phù hợp, không phải cả lớp không học.
Đường dẫn tuyệt đối không đưa vào kết quả. Source id dạng AGG:dayNN:kc_code trỏ về snapshot.

Chạy lại cần data BTC do người chấm cung cấp; gói công khai chỉ có aggregate, 5 ví dụ, protocol,
checksum và script. Không thể tái dựng bản data gốc từ gói nộp và không cố xác định danh tính.
