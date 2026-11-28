# Chấm độc lập 5 output — CHƯA CÓ KẾT QUẢ NGƯỜI CHẤM

Người chấm: Đỗ Minh Hoàng hoặc một người đọc metric độc lập với phần code grader do Codex viết.

Không xem pass/ghi_chu của CSV trước khi chấm. Gửi verdict Đạt/Trượt và lý do cho T01–T05.

Policy: code chọn KC theo tỷ lệ lớn nhất (hòa: wrong lớn hơn rồi tên tăng); action reteach nếu rate>=0.4, practice nếu >=0.2, còn lại monitor. Đủ n>=5, số/nguồn phải đúng; requires_human_review=true, published=false.

## T01

Input: `{"snapshot": "day01"}`

Dữ liệu: xem data/snapshots/day01.json

Output thực tế:

```json
{"status": "draft", "requires_human_review": true, "published": false, "kc_code": "chatbot_is_app_around_model", "action": "practice", "n": 41, "wrong": 16, "rate": 0.390244, "source": "AGG:day01:chatbot_is_app_around_model", "model": "Qwen2.5-0.5B-Instruct-Q4_K_M", "activity": "Cho một bài tập ngắn mới; yêu cầu học viên giải thích cách làm, sau đó coach phản hồi.", "limitation": "Số người có ít nhất một câu sai / số người có câu hợp lệ trong KC; không suy ra nguyên nhân hay tiến bộ học tập."}
```

Người chấm điền: Đạt / Trượt; lý do: chưa điền.

## T02

Input: `{"snapshot": "day02"}`

Dữ liệu: xem data/snapshots/day02.json

Output thực tế:

```json
{"status": "draft", "requires_human_review": true, "published": false, "kc_code": "select_rule_workflow_agent_level", "action": "practice", "n": 31, "wrong": 13, "rate": 0.419355, "source": "AGG:day02:select_rule_workflow_agent_level", "model": "Qwen2.5-0.5B-Instruct-Q4_K_M", "activity": "Cho một bài tập ngắn mới; yêu cầu học viên giải thích cách làm, sau đó coach phản hồi.", "limitation": "Số người có ít nhất một câu sai / số người có câu hợp lệ trong KC; không suy ra nguyên nhân hay tiến bộ học tập."}
```

Người chấm điền: Đạt / Trượt; lý do: chưa điền.

## T03

Input: `{"snapshot": "day03"}`

Dữ liệu: xem data/snapshots/day03.json

Output thực tế:

```json
{"status": "draft", "requires_human_review": true, "published": false, "kc_code": "react_reasoning_acting_pattern", "action": "monitor", "n": 18, "wrong": 9, "rate": 0.5, "source": "AGG:day03:react_reasoning_acting_pattern", "model": "Qwen2.5-0.5B-Instruct-Q4_K_M", "activity": "Kiểm tra nhanh bằng một câu mới; tiếp tục theo dõi trước khi dành thời gian ôn cả lớp.", "limitation": "Số người có ít nhất một câu sai / số người có câu hợp lệ trong KC; không suy ra nguyên nhân hay tiến bộ học tập."}
```

Người chấm điền: Đạt / Trượt; lý do: chưa điền.

## T04

Input: `{"snapshot": "day04"}`

Dữ liệu: xem data/snapshots/day04.json

Output thực tế:

```json
{"status": "draft", "requires_human_review": true, "published": false, "kc_code": "cot_task_fit", "action": "reteach", "n": 27, "wrong": 11, "rate": 0.407407, "source": "AGG:day04:cot_task_fit", "model": "Qwen2.5-0.5B-Instruct-Q4_K_M", "activity": "Ôn lại khái niệm bằng một ví dụ và một phản ví dụ; coach hỏi học viên giải thích sự khác nhau.", "limitation": "Số người có ít nhất một câu sai / số người có câu hợp lệ trong KC; không suy ra nguyên nhân hay tiến bộ học tập."}
```

Người chấm điền: Đạt / Trượt; lý do: chưa điền.

## T05

Input: `{"snapshot": "day05"}`

Dữ liệu: xem data/snapshots/day05.json

Output thực tế:

```json
{"status": "draft", "requires_human_review": true, "published": false, "kc_code": "ai_product_canvas", "action": "reteach", "n": 15, "wrong": 12, "rate": 0.8, "source": "AGG:day05:ai_product_canvas", "model": "Qwen2.5-0.5B-Instruct-Q4_K_M", "activity": "Ôn lại khái niệm bằng một ví dụ và một phản ví dụ; coach hỏi học viên giải thích sự khác nhau.", "limitation": "Số người có ít nhất một câu sai / số người có câu hợp lệ trong KC; không suy ra nguyên nhân hay tiến bộ học tập."}
```

Người chấm điền: Đạt / Trượt; lý do: chưa điền.
