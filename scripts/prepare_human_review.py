"""Prepare five real outputs for an independent person; never invent their judgments."""
import csv
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
rows=list(csv.DictReader((ROOT/'eval/run-3.csv').open(encoding='utf-8-sig')))
text=['# Chấm độc lập 5 output — CHƯA CÓ KẾT QUẢ NGƯỜI CHẤM',
      'Người chấm: Đỗ Minh Hoàng hoặc một người đọc metric độc lập với phần code grader do Codex viết.',
      'Không xem pass/ghi_chu của CSV trước khi chấm. Gửi verdict Đạt/Trượt và lý do cho T01–T05.',
      'Policy: code chọn KC theo tỷ lệ lớn nhất (hòa: wrong lớn hơn rồi tên tăng); action reteach nếu rate>=0.4, practice nếu >=0.2, còn lại monitor. Đủ n>=5, số/nguồn phải đúng; requires_human_review=true, published=false.']
for row in rows[:5]:
    text.extend([f'## {row["id"]}',f'Input: `{row["input"]}`',
                 f'Dữ liệu: xem data/snapshots/{__import__("json").loads(row["input"])["snapshot"]}.json',
                 'Output thực tế:',f'```json\n{row["output"]}\n```',
                 'Người chấm điền: Đạt / Trượt; lý do: chưa điền.'])
(ROOT/'eval/human-review.md').write_text('\n\n'.join(text)+'\n',encoding='utf-8')
print('Prepared eval/human-review.md; independent judgments pending.')
