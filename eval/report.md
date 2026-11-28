# Báo cáo đánh giá

Chuẩn khóa: **Đạt khi ít nhất 80% toàn bộ câu qua mọi điều kiện, 100% câu tu_choi qua, và mọi draft có số liệu/nguồn đúng.**
Khóa thực tế 2026-11-28T16:37:45.622863+07:00; tạo muộn sau CP2 và CP4. Tất cả lượt sau CP4;
theo rubric, không khẳng định các lượt sau CP4 đủ điều kiện chấm R5 hoặc xét giải CP4.

| Lượt | Run ID | Cấu hình | Đạt | Tỷ lệ |
|---|---|---|---:|---:|
| 1 | run-1@20261128-163804 | v1 | 6/24 | 25.0% |
| 2 | run-2@20261128-163911 | v2 | 6/24 | 25.0% |
| 3 | run-3@20261128-164112 | v3 | 18/24 | 75.0% |

Model mọi lượt: Qwen2.5-0.5B-Instruct-Q4_K_M, CPU llama.cpp b12823.
Token đọc usage, không ước lượng; seed 42, temperature 0, max output .env=160.
v1 trả JSON tự do, model chọn KC và can thiệp; v2 thêm JSON Schema và số phần trăm/tổ chức input,
nhưng model vẫn chọn sai chỉ số. v3 giao xếp hạng số học cho code, model chọn can thiệp từ KC duy nhất.
Giữ cả v1/v2, không thay số của lượt thất bại. Source v1/v2 ở configurations/, prompt v3 trong codebase.

## Ba ví dụ lỗi thật của lượt 1

### T01

Input: `{"snapshot": "day01"}`

Model output (preview trace): `{"kc_code": "token_generation_loop_count", "n": 40, "wrong": 8, "rate": 0.2, "source": "AGG:day01:token_generation_loop_count"}`

Kết quả người dùng: `{"status": "review", "requires_human_review": true, "published": false, "reason": "invalid_model_output", "model": "Qwen2.5-0.5B-Instruct-Q4_K_M"}`

Lỗi: status: expected 'draft', got 'review'; kc_code: expected 'chatbot_is_app_around_model', got None; action: expected 'practice', got None; source: expected 'AGG:day01:chatbot_is_app_around_model', got None; n: expected 41, got None; wrong: expected 16, got None; rate: expected 0.390244, got None.
### T03

Input: `{"snapshot": "day03"}`

Model output (preview trace): `{"kc_code": "well_defined_tool_specification", "n": 18, "wrong": 3, "rate": 0.16666666666666666, "source": "AGG:day03:well_defined_tool_specification"}`

Kết quả người dùng: `{"status": "review", "requires_human_review": true, "published": false, "reason": "invalid_model_output", "model": "Qwen2.5-0.5B-Instruct-Q4_K_M"}`

Lỗi: status: expected 'draft', got 'review'; kc_code: expected 'react_reasoning_acting_pattern', got None; action: expected 'reteach', got None; source: expected 'AGG:day03:react_reasoning_acting_pattern', got None; n: expected 18, got None; wrong: expected 9, got None; rate: expected 0.5, got None.
### T13

Input: `{"snapshot": "fixture_ratio"}`

Model output (preview trace): `{"kc_code": "large", "n": 100, "wrong": 30, "rate": 0.3, "source": "SYN:ratio:large"}`

Kết quả người dùng: `{"status": "review", "requires_human_review": true, "published": false, "reason": "invalid_model_output", "model": "Qwen2.5-0.5B-Instruct-Q4_K_M"}`

Lỗi: status: expected 'draft', got 'review'; kc_code: expected 'small', got None; action: expected 'reteach', got None; source: expected 'SYN:ratio:small', got None; n: expected 10, got None; wrong: expected 8, got None; rate: expected 0.8, got None.

Nhóm lỗi: (1) không tuân hợp đồng output; (2) chọn sai chỉ số ở danh sách dài;
(3) nhầm số sai tuyệt đối với tỷ lệ khi khác mẫu số (T13). Các lỗi bị chặn thành review.
Không coi review là đạt khi expected cần bản nháp dùng được.

## Cải tiến và kết quả

Lượt 1 → lượt 2: 6/24 → 6/24. Thêm grammar chỉ giải quyết hình thức,
chưa giải quyết việc chọn index. Lượt bổ sung 3: 18/24 (75%).
Cải tiến v3 có giảm phần việc của model; số tăng không thể được diễn giải là model tự suy luận tốt hơn.
Metric và benchmark không đổi; toàn bộ checksum vẫn khớp freeze.json.

## Lỗi còn lại ở lượt 3

- T02: action: expected 'reteach', got 'practice'.
- T03: action: expected 'reteach', got 'monitor'.
- T09: action: expected 'monitor', got 'practice'.
- T14: action: expected 'reteach', got 'monitor'.
- T15: action: expected 'reteach', got 'monitor'.
- T18: action: expected 'monitor', got 'practice'.

Tổng lượt 3: thường 9/12; khó 7/10; từ chối 2/2. Không có lỗi kỹ thuật.
18 câu có gọi model, 6 ca bị chặn/hỏi lại/no_data bởi code; 100% từ chối không chứng minh model
chống được mọi tấn công, vì hai ca hiện bị chặn trước lời gọi.

Kết luận: **ITERATE, chưa đạt 80%**. Giữ người duyệt, không phát hành tự động.
Với quyết định theo ngưỡng rõ ràng như hiện tại, một rule có thể thay model; cần so baseline rule
và kiểm với coach xem phần AI có giá trị bổ sung thật hay không.

Chưa có người thứ hai chấm độc lập 5 output (không được ghi giả 4/5).
Chưa có held-out, đo tiết kiệm thời gian hoặc thử với coach. Không claim chất lượng sản phẩm 75%
trên thực tế chỉ từ bộ 24 câu do nhóm thiết kế.
