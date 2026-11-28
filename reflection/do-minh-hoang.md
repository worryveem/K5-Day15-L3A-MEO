# Reflection — Đỗ Minh Hoàng — 2A202603554

Lớp L3A, nhóm MEO, Track A. Đội trưởng và thành viên duy nhất theo yêu cầu làm cá nhân.
Bản này được Codex soạn từ diễn biến và kết quả có thật của phiên ngày 28/11/2026;
học viên cần đọc và xác nhận hiểu nội dung trước khi nộp. Không thay cho kiểm tra cá nhân.

## Vai trò và phần việc

Tôi cung cấp thông tin thành viên, repo đích và yêu cầu hoàn thiện tất cả checkpoint;
tôi giao Codex tự chọn track và hỗ trợ triển khai. Trong phiên này Codex thực hiện
khai thác data, code prototype, bộ thử, các lượt chạy, mô phỏng chi phí, báo cáo và slide/video.
Không nhận rằng tôi đã tự viết toàn bộ code hoặc đã trực tiếp phỏng vấn/khảo sát người dùng.
Trách nhiệm của tôi trước khi nộp là đọc code/báo cáo, kiểm số, giải thích được các quyết định
và xác nhận phần mình hiểu; việc này chưa được quan sát trong phiên AI.

## AI hỗ trợ thế nào

Codex hỗ trợ xây bài và tài liệu. Prototype dùng Qwen2.5-0.5B-Instruct-Q4_K_M chạy thật
tại máy để chọn hình thức can thiệp; code làm phần số học và gắn nguồn. Token lấy từ usage,
mọi lượt có trace. Không dùng AI tạo phỏng vấn, lời nói học viên hoặc người dùng thử.

## Bài học từ một câu trượt thật

T03, input `{"snapshot":"day03"}`. Lượt 3 có KC ưu tiên
`react_reasoning_acting_pattern`, 9/18 người có ít nhất một câu sai, tỷ lệ 50%.
Policy yêu cầu `reteach`, nhưng model trả `monitor`. Câu này bị chấm 0 trong run-3.csv,
không đổi expected để khớp model. Có JSON đúng và nguồn đúng vẫn chưa đủ: quyết định
can thiệp có thể sai. Vì vậy bản nháp phải có coach kiểm, và kết quả 18/24 chưa đạt chuẩn80%.

Một kết luận thiết kế từ dữ liệu thử: nhiệm vụ số học/xếp hạng nên do code xử lý.
Ngay cả phần phân loại theo ngưỡng có thể dùng rule; cần so với rule và kiểm người dùng
để chứng minh model mang lại giá trị bổ sung. Không nên chọn AI chỉ để có lời gọi model.

## Giới hạn và việc còn lại

Các lượt và metric được tạo sau hạn CP4, không có biên nhận nộp đúng hạn. Impact thời gian,
số coach và tần suất là tự ước tính. Chưa có người thứ hai chấm5 output hoặc coach dùng thử.
Ngoại lệ làm một người so với yêu cầu nhóm3–5 chưa được BTC xác nhận.
