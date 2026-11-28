# Bằng chứng pain — tín hiệu từ data thật

Nguồn BTC: pre-class từ 05/11 đến 25/11/2026. Data gốc giữ ngoài gói nộp.
Phân tích ngày 28/11/2026. Nguồn đã dùng: đào dữ liệu; chưa dùng phỏng vấn hoặc khảo sát.

| Chỉ số | x/N | Tỷ lệ | Mẫu số |
|---|---:|---:|---|
| Câu lần đầu sai | 424/2.478 | 17,11% | Chỉ lan_thu=1, was_correct True/False, có lesson/KC |
| Người có ít nhất một câu sai | 73/123 | 59,35% | Người có câu đủ điều kiện, không phải 721 tài khoản |
| Người có hoạt động | 436/721 | 60,47% | events.csv / learners.csv |
| Làm lại | 18 dòng / 9 người | Không suy rộng | Mọi nguồn trong answers.csv, lan_thu>1 |
| Chat | 1.260 lượt | Không chấm nội dung | Bộ data không chứa câu chữ |

Ví dụ KC Day05 `ai_product_canvas`: 12/15 người có ít nhất một câu sai (80%).
Đây là tín hiệu chọn nội dung, không phải đánh giá từng học viên hay kết luận bài giảng sai.

## Năm ví dụ nguyên văn

Trích đúng giá trị các cột của answers.csv; không phải lời nói hoặc phản hồi tự do của học viên.
Không xuất mã học viên. Nguồn từng dòng: id đối chiếu trong file BTC; checksum trong stats.json.

| id | nguon | kc_code | lan_thu | was_correct |
|---|---|---|---:|---|
| A00012 | `pre_post_post` | `gate_severity_and_strictness` | 1 | `False` |
| A00027 | `pre_post_post` | `agent_loop_guardrails` | 1 | `False` |
| A00031 | `pre_post_post` | `double_diamond_problem_discovery` | 1 | `False` |
| A00049 | `pre_post_post` | `adoption_vs_outcome_metrics` | 1 | `False` |
| A00052 | `pre_post_post` | `ai_boom_data_architecture_hardware` | 1 | `False` |

## Kết luận và giới hạn

Data cho thấy có nội dung đáng để coach kiểm tra thêm. Chưa biết coach đang xử lý thế nào,
có thật sự mất thời gian hay không và can thiệp nào giúp học tốt hơn. Cần gặp coach để kiểm lại.
Không có câu chữ học viên, không được dựng trích dẫn chat; data training-ops giả lập không dùng làm pain.
Không suy rộng 17,11% thành tỷ lệ toàn khoá hoặc dùng so sánh chế độ maic/tutor.

Tái lập: `python scripts/mine_evidence.py --data-dir PATH_TO_BTC_PRECLASS`.
Protocol: [protocol.md](protocol.md); script và SHA-256 nằm trong repo.
