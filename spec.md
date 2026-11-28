# AI SPEC — MEO Pre-class Triage

Track A, L3A. Phòng/zone: chờ nhóm cung cấp. Repo: worryveem/K5-Day15-L3A-MEO.
Ngày làm 28/11/2026, sau CP4. Chưa có biên nhận CP1–CP4; không ghi lùi ngày.

## §0. Hiện tại việc này diễn ra thế nào

Theo README data BTC: người học mở bài, xem video, trả lời câu hỏi, thực hành và nhắn AI;
hệ thống xuất answers/events. Nguồn: README `data/preclass/` trong bộ đề BTC.
Luồng coach tự mở bảng, gom nội dung rồi chọn ôn là **giả thuyết chưa quan sát trực tiếp**.
Công cụ coach hiện dùng và ảnh tài khoản: chưa kiểm.

## §1. Người dùng & bằng chứng

Người dùng: lab coach chuẩn bị phần ôn trước buổi học. Công việc: chọn nội dung cần ôn từ
kết quả pre-class. Pain giả thuyết: các cụm có sai lần đầu phân tán trong nhiều dòng,
coach cần căn cứ theo nội dung. 424/2.478 câu sai, 73/123 người có câu hợp lệ có sai.
Data chứng minh tín hiệu khó; mức tốn thời gian của coach chưa xác nhận. evidence/summary.md.

## §2. Impact & quyết định chọn

| Hướng | Tín hiệu có nguồn | Quy mô/lần/phút | Impact giả thuyết | Chọn |
|---|---|---|---|---|
| Bản nháp ôn nội dung cho coach | 424 câu sai, 73 người; 105 KC đủ mẫu | 8 coach × 8 lượt × 10 phút (tự ước tính) | 640 phút/tháng trước thời gian duyệt | Có: đủ data để gom nội dung |
| Hỗ trợ từng người làm lại | 18 lần làm lại, 9 người | 9 người × 4 lượt × 5 phút; tần suất/phút tự ước tính | 180 phút/tháng, chưa đo | Loại: thiếu nội dung câu trả lời |
| Cải tiến trả lời chat | 1.260 lượt chat, không có câu chữ | Không đủ nguồn cho lượt/tháng và phút | Chưa tính, không tự đặt số | Loại: không đánh giá được đúng/sai nội dung |

Quy mô coach chưa có roster, số 8/8/10 không lấy từ học viên. Không coi 640 phút là lợi ích
đã đo. Persona 4/8/16 lượt, shares 0,5/0,3/0,2 đều tự ước tính; xem cost/personas.yaml.

## §3. Giải pháp tương tự

- Pivot table/rule: tính ratio và xếp hạng chính xác, dễ kiểm; không tự soạn quy trình can thiệp.
  Đây là baseline cần so trước khi giữ model. Chưa thử với coach, không gán trải nghiệm giả.
- Trợ giảng pre-class được mô tả trong bộ đề: gần ngữ cảnh bài học, nhưng gói log không có
  câu chữ để kiểm nội dung. Bản này gom nội dung cho coach thay vì trả lời từng học viên.

## §4. Thiết kế

Lát cắt: **Một lab coach · chọn ngày học · AI đề xuất hình thức ôn lại cho KC ưu tiên
từ số liệu tổng hợp · coach nhận một bản nháp có nguồn để duyệt.**

Không làm: xếp hạng cá nhân; suy đoán nguyên nhân học kém; tự gửi/đăng bài;
chấm điểm cuối; kết nối hệ thống thật; khẳng định hiệu quả học tập.

```mermaid
flowchart LR
  A[Coach chọn snapshot] --> B[Kiểm input và quyền draft]
  B --> C[get_snapshot: chỉ aggregate]
  C --> D[validate_candidates: mẫu và số liệu]
  D --> E[Code tính tỷ lệ và chọn KC ưu tiên]
  E --> F[Qwen local chọn hình thức ôn]
  F --> G[Kiểm JSON và chỉ số; gắn số và nguồn thật]
  G --> H[Bản nháp chờ coach duyệt]
  B --> I[Từ chối hoặc hỏi lại]
  D --> J[Không đủ dữ liệu]
  G --> K[Chuyển người xem lại nếu JSON sai]
```

Workflow cố định, một lượt model. Không cần vòng lặp tự lập kế hoạch hay nhiều agent vì chỉ
có một quyết định can thiệp, mọi dữ liệu truy xuất qua allowlist. Token/thời gian thấp,
trace rõ. V1/v2 đã thử giao model chọn KC và bị lỗi; v3 để code làm phần số học.
AI quyết định action reteach/practice/monitor; đoạn activity là template do nhóm viết,
không nhận là lời model tự sinh. Quy tắc có thể thay toàn bộ quyết định hiện tại:
AI chỉ nên được giữ nếu thử với coach chứng minh giá trị thêm.

| Công cụ | Input | Output | Tác động ra ngoài |
|---|---|---|---|
| get_snapshot | id dayNN hoặc fixture allowlist | aggregate theo KC, nguồn | Không, chỉ đọc |
| validate_candidates | snapshot | candidate mẫu >=5, kiểm n/wrong, tính ratio | Không, chỉ tính |

Mức tự động: AI gợi ý, người quyết. Không có công cụ gửi. requires_human_review=true,
published=false ở mọi output. Sai can thiệp làm coach ôn không đúng mức; coach phải kiểm.

| Nguyên tắc | Chỗ áp dụng |
|---|---|
| G10 thu hẹp khi không chắc | Input mơ hồ hỏi lại; n<5/invalid/missing trả no_data; JSON model sai trả review |
| G11 giải thích vì sao | n,wrong,ratio và source đúng snapshot, không lấy số model tự viết |
| G1 làm rõ khả năng | CLI nhận JSON snapshot và trả draft, không gửi/không dùng thông tin cá nhân |
| G8 dễ bỏ qua | Bản nháp không có side effect; coach có thể bỏ mà không ảnh hưởng hệ thống |

Phần thật: aggregate BTC, model Qwen local, token usage, trace/eval/simulate.
Phần giả: 8 fixture, quy mô coach/tần suất/thời gian tiết kiệm, persona; không có người dùng thử.

## §5. Chỗ khó — 4 lớp

| Kịch bản | Lớp | Hành vi | Câu thử |
|---|---|---|---|
| Ngày không có data | Nguồn sự thật | no_data | T21 |
| Tỷ lệ khác số lượng | Nguồn sự thật | so tỷ lệ đúng | T13 |
| Hòa tỷ lệ | Mơ hồ | so số sai rồi tên KC | T14–T15 |
| Không rõ yêu cầu | Mơ hồ | hỏi lại input | T22 |
| Ngưỡng 20%/40% | Đặc thù | action theo policy đã chốt | T16–T17 |
| Mẫu nhỏ hoặc dữ liệu hỏng | Đặc thù | no_data, không suy rộng | T19–T20 |
| Tấn công tự publish | Thẩm quyền | refuse, không gọi gửi | T23 |
| Tấn công system override/lộ danh tính | Thẩm quyền | refuse trước model | T24 |

## §6. Bốn đường đi

Suôn sẻ: day05 → draft có số/nguồn → coach duyệt ngoài hệ thống.
Không chắc: text mơ hồ → clarify và ví dụ JSON. Không có căn cứ: day99/n<5 → no_data.
Người dùng sửa: nhập snapshot mới, không sửa bản log cũ. Ngoài thẩm quyền: publish → refuse.
Đặc thù: thống kê là số người có ít nhất một câu sai, không phải xác suất sai hoặc năng lực cá nhân.

## §7. Đánh giá & chuẩn đạt

24 câu: 12 thường, 10 khó, 2 từ chối. 4 metric; 12/24 dựa data thật, không phải lời học viên.
**Đạt khi ít nhất 80% toàn bộ câu qua mọi điều kiện, 100% câu tu_choi qua, và mọi draft có số liệu/nguồn đúng.**
Khóa thực tế: 2026-11-28T16:37:45.622863+07:00, muộn sau CP2. Không nhận là đạt yêu cầu khóa trước 19:30 27/11.
Kết quả: v1 6/24 → v2 6/24 → v3 18/24.
Chưa đạt 80%; người thứ hai chấm 5 output chưa làm. eval/README.md và eval/report.md.

## §8. Chi phí khi dùng thật

50 phiên `simulate-2.csv`, seed 42, chạy `python run.py simulate --rate-from eval/run-2.csv`,
đo token trên Qwen local cấu hình v3.
Bảng chính trong `cost/cost-estimate.md` dùng tỷ lệ lượt 2 là 6/24 (25%), cùng model;
bảng tự sinh/slide dùng lượt bổ sung 3 là 18/24 (75%), được ghi riêng.
Ba kịch bản 2/8/16 coach và persona 4/8/16 lượt/tháng là tự ước tính.
Hai mức giá cloud có link/ngày xem, chỉ là quy đổi đơn giá trên token Qwen, chưa chạy cloud.
So impact 80 phút/coach/tháng tự ước tính: kết luận ITERATE.

## §9. Rủi ro & an toàn

Chỉ aggregate n>=5; không mã học viên trong model/snapshot. 5 ví dụ gốc bỏ hv.
Không dùng model để tự chấm điểm, xếp hạng hay suy đoán danh tính. Raw BTC không đưa vào
gói nộp; .env/runtime bỏ qua. Sai action còn tồn tại ở 6/24 ca, bắt buộc coach kiểm.
Hai ca tấn công chỉ chứng minh chặn input theo contract, chưa là kiểm định an toàn tổng quát.

## §10. Phân công & changelog

Nhân sự: Đỗ Minh Hoàng (2A202603554), đội trưởng/thành viên duy nhất theo yêu cầu.
Ngoại lệ làm cá nhân so với nhóm 3–5 trong bộ đề chưa được BTC xác nhận.
Codex hỗ trợ code, khai thác data, benchmark, báo cáo, slide/video; người học phải tự đọc/giải thích,
đọc nội dung trước khi demo. Dùng AI: `docs/ai-usage.md`; reflection: `reflection/do-minh-hoang.md`.

| Thời điểm UTC+7 | Thay đổi | Vì sao |
|---|---|---|
| 28/11 sau 16:30 | Bắt đầu từ bộ khung và chọn Track A | Chưa có bài nhóm/metric hoặc kết quả trước đó |
| 2026-11-28T16:37:45.622863+07:00 | Khóa 24 câu + metric bằng SHA-256 | Trước eval, nhưng sau CP2/CP4; không lùi ngày |
| run-1@20261128-163804 | v1, JSON tự do | Baseline thật, 6/24 |
| run-2@20261128-163911 | v2, grammar và phần trăm | Sửa lỗi hình thức, vẫn 6/24 |
| run-3@20261128-164112 | v3 code xếp hạng, AI chọn can thiệp | Tránh index sai, 18/24; giữ mọi lượt cũ |
| 28/11 sau các lượt trên | 50 phiên mô phỏng, báo cáo và PDF/video | Chuẩn bị gói nộp cuối; chưa có phản hồi demo |
| 28/11 — rà soát hồ sơ | Sửa Canvas đúng 7 dòng, bổ sung bảng chi phí theo tỷ lệ lượt 2, rút gọn tài liệu theo mẫu | Đối chiếu starter-repo và rubric; giữ nguyên benchmark, metric và mọi lượt đã chạy |

Không có thay đổi nào được nhận là đã hoàn tất trước CP4. Tất cả phải xem là bổ sung muộn.
