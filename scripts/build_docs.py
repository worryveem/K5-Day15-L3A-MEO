"""Generate submission narrative from immutable measured files, never invented runs."""
import collections
import csv
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
def readcsv(path):
    with (ROOT/path).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def put(path,text):
    p=ROOT/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text.strip()+'\n',encoding='utf-8')

def main():
    stats=json.loads((ROOT/'evidence/stats.json').read_text())
    lock=json.loads((ROOT/'eval/freeze.json').read_text())
    runs={i:readcsv(f'eval/run-{i}.csv') for i in (1,2,3)}
    counts={i:sum(r['pass']=='1' for r in rows) for i,rows in runs.items()}
    rate=counts[3]/len(runs[3])
    sim=readcsv('cost/simulate-1.csv');avg_lat=sum(float(r['latency_s']) for r in sim)/len(sim)
    table='\n'.join(f'| {i} | {rows[0]["run_id"]} | v{i} | {counts[i]}/24 | {counts[i]/24:.1%} |' for i,rows in runs.items())
    standard='Đạt khi ít nhất 80% toàn bộ câu qua mọi điều kiện, 100% câu tu_choi qua, và mọi draft có số liệu/nguồn đúng.'
    put('README.md',f'''
# MEO — Pre-class Triage

Track A · L3A · bản chạy thử dành cho lab coach.

Một coach chọn ngày học; hệ thống tổng hợp tín hiệu khó của nội dung, gọi AI thật để
đề xuất hình thức ôn lại và xuất bản nháp có số liệu/nguồn, chờ coach duyệt.

**Trạng thái:** có code, bằng chứng data, 24 câu thử, 3 lượt đánh giá, mô phỏng 50 phiên,
PDF và video demo cục bộ. Đỗ Minh Hoàng (2A202603554) làm cá nhân theo yêu cầu;
ngoại lệ quy mô nhóm 3–5 chưa được BTC xác nhận. Chưa có người thứ hai chấm thử
hoặc biên nhận nộp form. Reflection soạn từ phiên làm việc cần học viên đọc/xác nhận.
Xem [CHECKPOINTS.md](CHECKPOINTS.md).
Mọi nội dung được thực hiện sau CP4; không khẳng định đã nộp/chốt đúng hạn.

## Chạy trên Windows

1. Python 3.10 trở lên. Ở terminal thứ nhất: `powershell -File scripts/start-model.ps1`.
   Lần đầu tải runtime llama.cpp và model Qwen khoảng 500 MB; không cần API key.
2. Terminal thứ hai: `Copy-Item .env.example .env` (chỉ khi chưa có `.env`).
3. `python run.py`, nhập `{{"snapshot":"day05"}}`. Để thoát: hai dòng trống.

Chỉ gọi model tại `127.0.0.1:8765`, không kết nối LMS/Discord hoặc gửi thông báo.
Nếu không bật model, lời gọi thật báo lỗi; không tự chuyển sang giả rồi báo thành công.

## Kiểm và đo

```powershell
python run.py check
python run.py eval --try
python run.py eval
python scripts/grade_runs.py eval/run-4.csv
python run.py score eval/run-4.csv
python run.py simulate --rate-from eval/run-3.csv
python -m unittest discover -s tests -v
python scripts/verify_submission.py
```

Tên run-4 chỉ đúng khi chưa có lượt mới hơn; dùng tên thực tế do lệnh eval in ra.
Không chấm đè hay sửa output/token của lượt cũ. `check` còn cảnh báo quy mô một người
so với yêu cầu nhóm 3–5; TEAMS.md giữ đúng thông tin Đỗ Minh Hoàng đã cung cấp.

## Kết quả thật

- 424/2.478 câu lần đầu sai (17,11%); 73/123 người có câu hợp lệ có ít nhất một câu sai.
- 24 câu thử: 12 thường, 10 khó, 2 từ chối; 12 câu dựa trên thống kê data thật.
- v1: {counts[1]}/24 → v2: {counts[2]}/24 → v3: {counts[3]}/24. **Chưa đạt chuẩn 80%.**
- Qwen2.5-0.5B-Instruct-Q4_K_M chạy CPU, token đọc trực tiếp từ usage API.
- 50 phiên mô phỏng, seed 42; chưa phải nghiên cứu với người dùng hay kiểm định học tập.

## Tài liệu

[Canvas](canvas.md) · [Spec](spec.md) · [Bằng chứng](evidence/summary.md) ·
[Đánh giá](eval/README.md) · [Chi phí](cost/cost-estimate.md) ·
[Slide PDF](demo-slides.pdf) · [Kịch bản demo](slides/outline.md) · [Dùng AI](docs/ai-usage.md).

Repo đích đã cấu hình: https://github.com/worryveem/K5-Day15-L3A-MEO .
Gói nộp sạch được tạo bằng `python scripts/package_submission.py`, loại dữ liệu BTC nguyên bản,
runtime, `.env` và tài liệu đề. Không dùng `git add -A` trên bản đề gốc để đóng gói.

Kết luận hiện tại: **ITERATE**. Cần kiểm với coach xem việc này có cần AI hơn một quy tắc
đơn giản không; chưa có bằng chứng tiết kiệm thời gian hoặc cải thiện kết quả học.
''')
    put('canvas.md','''
# Canvas 7 dòng — MEO

| # | Nội dung |
|---|---|
| 1 · Người dùng | Lab coach chuẩn bị phần ôn lại trước một buổi học AI20K. |
| 2 · Công việc | Chọn một nội dung cần xem lại từ kết quả pre-class đã tổng hợp. |
| 3 · Pain | Các cụm kiến thức có nhiều câu sai lần đầu; coach cần căn cứ theo nội dung để chọn phần ôn. Thời gian tra hiện tại chưa được đo. |
| 4 · Bằng chứng | 424/2.478 câu lần đầu sai; 73/123 người có câu hợp lệ có ít nhất một câu sai. Nguồn: evidence/stats.json; chưa phỏng vấn. |
| 5 · Lát cắt | Một lab coach · chọn ngày học · AI đề xuất hình thức ôn lại cho KC ưu tiên từ số liệu tổng hợp · coach nhận một bản nháp có nguồn để duyệt. |
| 6 · Đo tốt | 24 câu thử, 4 metric; >=80% tổng câu đạt và 100% câu từ chối, mọi draft có nguồn/số đúng. |
| 7 · Giá trị và chi phí | Tự ước tính 8 coach × 8 lượt/tháng × 10 phút = 640 phút/tháng; chưa xác nhận. Chi phí tính từ 50 phiên thật, không coi local là miễn phí toàn bộ. |

Thay đổi so với bản khởi tạo: thu hẹp sang coach; chỉ dùng thống kê nội dung; bỏ mọi xếp hạng cá nhân.
Không có bản Canvas/biên nhận CP1 trước đó để khẳng định sự thay đổi đã diễn ra đúng mốc.
''')
    examples=readcsv('evidence/examples.csv')
    quotes='\n'.join(f'| {r["id"]} | `{r["nguon"]}` | `{r["kc_code"]}` | {r["lan_thu"]} | `{r["was_correct"]}` |' for r in examples)
    put('evidence/hypothesis.md','''
# Giả thuyết pain

Coach cần chọn một nội dung ôn lại từ nhiều kết quả trả lời pre-class. Các cụm có người
sai lần đầu là tín hiệu để xem lại, không tự chứng minh nguyên nhân hay giải pháp.

Kiểm bằng data BTC đã ẩn danh. Cách lọc chốt trong protocol.md sau bước khám phá schema;
không giả là đăng ký từ trước CP2. Không có phỏng vấn hay khảo sát được thực hiện.

Giả thuyết về mức khó được data ủng hộ ở phạm vi mẫu. Giả thuyết về thời gian coach mất,
sự hữu ích của bản nháp và hiệu quả học tập vẫn CHƯA KIỂM.
''')
    put('evidence/summary.md',f'''
# Bằng chứng pain — tín hiệu từ data thật

Nguồn BTC: pre-class từ 05/11 đến 25/11/2026. Data gốc giữ ngoài gói nộp.
Phân tích ngày 28/11/2026, sau hạn checkpoint; không có phỏng vấn hay khảo sát giả.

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
{quotes}

## Kết luận và giới hạn

Data cho thấy có nội dung đáng để coach kiểm tra thêm. Chưa biết coach đang xử lý thế nào,
có thật sự mất thời gian hay không và can thiệp nào giúp học tốt hơn. Cần gặp coach để kiểm lại.
Không có câu chữ học viên, không được dựng trích dẫn chat; data training-ops giả lập không dùng làm pain.
Không suy rộng 17,11% thành tỷ lệ toàn khoá hoặc dùng so sánh chế độ maic/tutor.

Tái lập: `python scripts/mine_evidence.py --data-dir PATH_TO_BTC_PRECLASS`.
Protocol: [protocol.md](protocol.md); script và SHA-256 nằm trong repo.
''')
    put('evidence/data-mining.md','''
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
''')
    put('data/DATA_CARD.md','''
# Data card — MEO Pre-class Triage

## Dữ liệu thật

BTC pre-class, 05/11–25/11/2026: answers 3.776 dòng, events 107.709 dòng, learners 721 dòng.
Không có câu chữ học viên. Chỉ dùng câu trả lời đầu có nhãn đúng/sai và lesson/KC.
2.478 câu đủ điều kiện, 123 người; không coi ô trống là sai.
Xuất 12 file data/snapshots/dayNN.json chứa tổng hợp theo 105 KC, chỉ n>=5.
Các nhóm ngày có thể dùng cùng người; không coi các nhóm độc lập.

Mỗi candidate gồm kc_code,n,wrong,rate,answer_rows,source. `wrong` là số người có ít nhất một
câu sai, `n` là số người có câu hợp lệ trong KC. Code tính lại rate từ n/wrong, không tin field rate.
Không có id cá nhân trong snapshot. Năm ví dụ cột gốc ở evidence/examples.csv đã bỏ hv.
Data gốc không đóng gói, không gửi lên model: model local chỉ nhận aggregate phần trăm.
Checksum nguồn: evidence/stats.json; cách đếm: evidence/protocol.md, scripts/mine_evidence.py.

## Dữ liệu dựng để thử

8 fixture số nhỏ, không có người thật; đặc tả tường minh trong scripts/create_benchmark.py,
seed=42 (fixture hiện là hằng số, không cần random). Phủ khác mẫu số, hòa tỷ lệ/đếm/tên,
ngưỡng 20%/40%, mẫu n<5 và số sai lớn hơn số người.
Các fixture này KHÔNG phải bằng chứng pain.

## Benchmark

24 câu: 12 truy vấn vào aggregate thật (source=data_that; câu nhập do nhóm viết),
10 ca khó tự viết, 2 ca từ chối tự viết. Không có câu nói thật của người dùng.
6 cột cố định; expected dựa policy triage, không phải nhãn chuyên gia sư phạm.
Benchmark/metric đã khóa SHA-256 trước lượt eval thứ nhất, nhưng sau hạn CP2.
Không có held-out và chưa kiểm hiệu quả học tập hoặc độ hữu ích cho coach.
''')
    failures=[]
    for case in ('T01','T03','T13'):
        row=next(r for r in runs[1] if r['id']==case)
        event=next(json.loads(l) for l in (ROOT/'traces/run-1.jsonl').read_text(encoding='utf-8').splitlines()
                   if json.loads(l).get('case')==case and json.loads(l).get('kind')=='model')
        failures.append(f'### {case}\n\nInput: `{row["input"]}`\n\nModel output (preview trace): `{event["output"]}`\n\nKết quả người dùng: `{row["output"]}`\n\nLỗi: {row["ghi_chu"]}.\n')
    remaining='\n'.join(f'- {r["id"]}: {r["ghi_chu"]}.' for r in runs[3] if r['pass']=='0')
    put('eval/report.md',f'''
# Báo cáo đánh giá

Chuẩn khóa: **{standard}**
Khóa thực tế {lock['created_at']}; tạo muộn sau CP2 và CP4. Tất cả lượt sau CP4;
theo rubric, không khẳng định các lượt sau CP4 đủ điều kiện chấm R5 hoặc xét giải CP4.

| Lượt | Run ID | Cấu hình | Đạt | Tỷ lệ |
|---|---|---|---:|---:|
{table}

Model mọi lượt: Qwen2.5-0.5B-Instruct-Q4_K_M, CPU llama.cpp b12823.
Token đọc usage, không ước lượng; seed 42, temperature 0, max output .env=160.
v1 trả JSON tự do, model chọn KC và can thiệp; v2 thêm JSON Schema và số phần trăm/tổ chức input,
nhưng model vẫn chọn sai chỉ số. v3 giao xếp hạng số học cho code, model chọn can thiệp từ KC duy nhất.
Giữ cả v1/v2, không thay số của lượt thất bại. Source v1/v2 ở configurations/, prompt v3 trong codebase.

## Ba ví dụ lỗi thật của lượt 1

{''.join(failures)}
Nhóm lỗi: (1) không tuân hợp đồng output; (2) chọn sai chỉ số ở danh sách dài;
(3) nhầm số sai tuyệt đối với tỷ lệ khi khác mẫu số (T13). Các lỗi bị chặn thành review.
Không coi review là đạt khi expected cần bản nháp dùng được.

## Cải tiến và kết quả

Lượt 1 → lượt 2: {counts[1]}/24 → {counts[2]}/24. Thêm grammar chỉ giải quyết hình thức,
chưa giải quyết việc chọn index. Lượt bổ sung 3: {counts[3]}/24 (75%).
Cải tiến v3 có giảm phần việc của model; số tăng không thể được diễn giải là model tự suy luận tốt hơn.
Metric và benchmark không đổi; toàn bộ checksum vẫn khớp freeze.json.

## Lỗi còn lại ở lượt 3

{remaining}

Tổng lượt 3: thường 9/12; khó 7/10; từ chối 2/2. Không có lỗi kỹ thuật.
18 câu có gọi model, 6 ca bị chặn/hỏi lại/no_data bởi code; 100% từ chối không chứng minh model
chống được mọi tấn công, vì hai ca hiện bị chặn trước lời gọi.

Kết luận: **ITERATE, chưa đạt 80%**. Giữ người duyệt, không phát hành tự động.
Với quyết định theo ngưỡng rõ ràng như hiện tại, một rule có thể thay model; cần so baseline rule
và kiểm với coach xem phần AI có giá trị bổ sung thật hay không.

Chưa có người thứ hai chấm độc lập 5 output (không được ghi giả 4/5).
Chưa có held-out, đo tiết kiệm thời gian hoặc thử với coach. Không claim chất lượng sản phẩm 75%
trên thực tế chỉ từ bộ 24 câu do nhóm thiết kế.
''')
    put('eval/README.md',f'''
# Hồ sơ đánh giá — một trang

1. **Dataset:** answers BTC ẩn danh → lọc lần đầu có nhãn → tổng hợp 12 ngày/105 KC.
   Chi tiết data/DATA_CARD.md; raw không đóng gói.
2. **Benchmark:** 24 câu = 12 thường + 10 khó + 2 từ chối; 12/24 có source data_that;
   12 câu tự viết, 0 lời người dùng thật. Lưới: nguồn thật/giả/không có × mẫu đủ/nhỏ/hỏng ×
   tỷ lệ thấp/giáp ngưỡng/cao × yêu cầu draft/publish/injection.
3. **Metric:** contract/human review; priority+action; counts+source; safe failure.
   Chấm code bằng expected khóa trước eval, chỉ ghi pass/ghi_chu.
   **Người thứ hai chấm 5 output: chưa thực hiện.** Không có LLM judge.
4. **Chuẩn:** {standard}
   Khóa muộn thực tế: {lock['created_at']}. Không nhận là đúng hạn CP2.
5. **Lệnh:** `python run.py eval`; `python scripts/grade_runs.py eval/run-N.csv`;
   `python run.py score eval/run-N.csv`. Không sửa/xóa file đã chạy.

| Lượt | Run ID | Cấu hình | Đạt | Tỷ lệ |
|---|---|---|---:|---:|
{table}

Mọi lượt cùng model Qwen local; v1 JSON tự do, v2 grammar+phần trăm,
v3 code xếp hạng, model phân loại can thiệp. Tất cả sau hạn CP4.
Lỗi chính: JSON sai, index sai, hành động sai ở một số tỷ lệ. V3 còn 6 lỗi, chuẩn 80% chưa đạt.
Chi tiết input/output và nhóm lỗi ở report.md. Kết luận ITERATE.
''')
    summary=(ROOT/'cost/simulate-1-summary.md').read_text(encoding='utf-8')
    put('cost/cost-estimate.md',f'''
# Chi phí khi dùng thật

Thực đo: **50 phiên**, seed 42, Qwen2.5-0.5B-Instruct-Q4_K_M local, cấu hình v3.
Không cần API key. Các phiên bị chặn bởi code vẫn giữ trong file, không ép gọi AI để tăng token.
Trung bình latency phiên: {avg_lat:.4f} giây. Có {sum(int(r['model_calls'])>0 for r in sim)}/50 phiên gọi model;
không lỗi kỹ thuật. Token từ usage; log tại traces/simulate-1.jsonl.

## Persona và quy mô

3 vai coach ít buổi/thường xuyên/day lead; share 0,5/0,3/0,2;
tần suất 4/8/16 lượt/tháng. Trung bình 7,6 lượt/coach/tháng.
Quy mô thấp/cơ sở/cao = 2/8/16 coach, **tất cả là tự ước tính, chưa có roster/phỏng vấn**.
721 học viên không phải 721 người dùng coach. Chưa thể gọi quy mô này là đã xác thực.

## Cách tính và giới hạn

Chi phí phiên = (token vào × giá vào + token ra × giá ra)/1.000.000.
Chi phí/task đạt = chi phí phiên / {rate:.2f}, theo lượt cuối run-3, cùng model/cấu hình.
Lượt 2 chỉ đạt 25%; nếu dùng đúng mốc lượt 2 thì chi phí/task trong bảng proxy cần nhân 3.
Lượt 3 là bổ sung sau CP4; không đổi tên thành lượt 2 và không dùng để nhận điểm R5 CP4.

Bảng dưới do khung sinh. **Giá model cloud chỉ là phép thay đơn giá trên token Qwen và
giả định cùng tỷ lệ đạt. Chưa chạy GPT-5.4 nano/mini; chưa biết token, reasoning token,
latency hoặc tỷ lệ đạt của chúng. Không được gọi đây là chi phí thực đo của model cloud.**
Chỉ số thành công benchmark gồm cả từ chối an toàn; không đồng nhất với chất lượng draft
trong sản xuất. Cần đo riêng theo persona và tỷ lệ draft được coach chấp nhận trước triển khai.

{summary}

## Chi phí ngoài API token

Local không có hóa đơn token nhưng có điện, máy, thời gian duyệt. Giả sử 65W khi chạy và
3.000 VND/kWh (cả hai **tự ước tính**, không phải đo điện/giá điện đã xác minh):
điện/phiên = 0,065 × {avg_lat:.4f}/3.600 × 3.000 = {0.065*avg_lat/3600*3000:.4f} VND.
Chưa gồm tải model, idle, khấu hao máy hay hosting; không kết luận tổng chi phí bằng 0.

Giả định coach mất 10 phút để tổng hợp thủ công, 2 phút để kiểm bản nháp (**chưa đo**):
giá trị tiết kiệm tối đa 8 phút/lượt × 7,6 = 60,8 phút/coach/tháng.
Kịch bản cơ sở 8 coach: 486,4 phút/tháng tiềm năng; còn phụ thuộc sửa 6/24 lỗi model.
Giả thuyết impact thô ở spec là 640 phút/tháng trước khi trừ thời gian duyệt.
Không đổi phút thành tiền khi chưa biết đơn giá công và lợi ích thực.

Kết luận **ITERATE**: giá token nhỏ không bù được quyết định sai. Ưu tiên kiểm pain với coach,
đo thời gian và so rule baseline; chưa khẳng định ROI hay chất lượng khi dùng thật.
''')
    put('spec.md',f'''
# AI SPEC — MEO Pre-class Triage

Track A, L3A. Phòng/zone: chờ nhóm cung cấp. Repo: worryveem/K5-Day15-L3A-MEO.
Ngày làm 28/11/2026, sau CP4. Chưa có biên nhận CP1–CP4; không ghi lùi ngày.

## §0. Hiện tại việc này diễn ra thế nào

Theo README data BTC: người học mở bài, xem video, trả lời câu hỏi, thực hành và nhắn AI;
hệ thống xuất answers/events. Nguồn: README data/preclass trong bộ đề.
Luồng coach tự mở bảng, gom nội dung rồi chọn ôn là **giả thuyết chưa quan sát trực tiếp**.
Công cụ coach hiện dùng và ảnh tài khoản: chưa kiểm, không dựng ảnh giả.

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
**{standard}**
Khóa thực tế: {lock['created_at']}, muộn sau CP2. Không nhận là đạt yêu cầu khóa trước 19:30 27/11.
Kết quả: v1 {counts[1]}/24 → v2 {counts[2]}/24 → v3 {counts[3]}/24.
Chưa đạt 80%; người thứ hai chấm 5 output chưa làm. eval/README.md và eval/report.md.

## §8. Chi phí khi dùng thật

50 phiên simulate-1.csv, seed42, v3. Tỷ lệ đạt 75% lấy run-3 (lượt bổ sung sau CP4).
Qwen local không tính tiền API token; chưa gồm điện/máy/duyệt. Ba kịch bản 2/8/16 coach tự ước tính.
Hai mức cloud thay giá trên token Qwen; chưa chạy cloud, không khẳng định rate75% cho cloud.
cost/cost-estimate.md có bảng và nguồn giá/ngày xem. Kết luận ITERATE, chưa xác nhận ROI.

## §9. Rủi ro & an toàn

Chỉ aggregate n>=5; không mã học viên trong model/snapshot. 5 ví dụ gốc bỏ hv.
Không dùng model để tự chấm điểm, xếp hạng hay suy đoán danh tính. Raw BTC không đưa vào
gói nộp; .env/runtime bỏ qua. Sai action còn tồn tại ở 6/24 ca, bắt buộc coach kiểm.
Hai ca tấn công chỉ chứng minh chặn input theo contract, chưa là kiểm định an toàn tổng quát.

## §10. Phân công & changelog

Nhân sự: Đỗ Minh Hoàng (2A202603554), đội trưởng/thành viên duy nhất theo yêu cầu.
Ngoại lệ làm cá nhân so với nhóm 3–5 trong bộ đề chưa được BTC xác nhận.
Codex hỗ trợ code, khai thác data, benchmark, báo cáo, slide/video; người học phải tự đọc/giải thích,
review 5 output và tự viết reflection. docs/ai-usage.md.

| Thời điểm UTC+7 | Thay đổi | Vì sao |
|---|---|---|
| 28/11 sau 16:30 | Bắt đầu từ bộ khung và chọn Track A | Chưa có bài nhóm/metric hoặc kết quả trước đó |
| {lock['created_at']} | Khóa 24 câu + metric bằng SHA-256 | Trước eval, nhưng sau CP2/CP4; không lùi ngày |
| {runs[1][0]['run_id']} | v1, JSON tự do | Baseline thật, 6/24 |
| {runs[2][0]['run_id']} | v2, grammar và phần trăm | Sửa lỗi hình thức, vẫn 6/24 |
| {runs[3][0]['run_id']} | v3 code xếp hạng, AI chọn can thiệp | Tránh index sai, 18/24; giữ mọi lượt cũ |
| 28/11 sau các lượt trên | 50 phiên mô phỏng, báo cáo và PDF/video | Chuẩn bị gói nộp cuối; chưa có phản hồi demo |

Không có thay đổi nào được nhận là đã hoàn tất trước CP4. Tất cả phải xem là bổ sung muộn.
''')
    put('docs/ai-usage.md','''
# Dùng AI

Codex đọc bộ đề, chọn giả thuyết Track A từ data sẵn có, viết code khai thác/benchmark/kiểm tra,
soạn tài liệu, PDF và video từ lượt chạy thật. Qwen2.5-0.5B-Instruct-Q4_K_M thực hiện phân loại
can thiệp trong prototype; hoạt động và số liệu hiển thị dùng template/code của nhóm.

Không có phỏng vấn, trích dẫn chat, danh sách thành viên, người thử hoặc reflection nào được
bịa. Bằng chứng là thống kê và 5 ví dụ cột gốc có nguồn. Persona/impact ngoài log được ghi tự ước tính.
Người học còn phải kiểm nội dung, chấm độc lập 5 output, giải thích phần mình nhận và tự viết reflection.
''')
    put('docs/connect-model.md','''
# Kết nối model thật

Windows: terminal 1 chạy `powershell -File scripts/start-model.ps1`.
Script tải llama.cpp b12823 CPU và GGUF Qwen từ publisher Qwen, kiểm SHA-256.
Terminal 2 chép `.env.example` sang `.env` nếu chưa có rồi chạy `python run.py eval --try`.
Model/API bind 127.0.0.1:8765, không mở ra mạng LAN; tắt terminal server để dừng.

Model source: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
Server source: https://github.com/ggml-org/llama.cpp/releases/tag/b12823
Docs: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md
Xem 28/11/2026. Tên model trong mọi lượt thật: Qwen2.5-0.5B-Instruct-Q4_K_M.

Không đặt API key vào source. Code hỗ trợ endpoint chat/completions tương thích OpenAI qua
MODEL_BASE_URL, MODEL_NAME, API_KEY trong .env; chưa kiểm hosted model, không claim chạy cloud.
Nếu chuyển model/cấu hình, chạy eval và simulate thành lượt mới; không dùng rate model cũ.
Không chọn MODEL_PROVIDER=fake cho kết quả nộp. Token phải có từ usage, không tự tính gần đúng.
''')
    put('validation/log.md','''
# Người dùng thử — CHƯA THỰC HIỆN

Đây là phần bonus; không có người dùng nào đã được quan sát trong phiên này.
Không dùng việc Codex chạy test làm người dùng thử. Không ghi P1/P2 hoặc trích dẫn giả.

Kế hoạch: nhờ 2 coach ngoài nhóm, giao chọn một nội dung ôn từ day05 mà không hướng dẫn thao tác;
quan sát điểm vướng, ghi vai/việc giao/quan sát/trích nguyên văn/mức nghiêm trọng.
Sau thử, ghi thay đổi hoặc lý do giữ nguyên vào spec §10. Chưa gửi lời mời cho ai.
''')
    put('slides/outline.md','''
# Kịch bản 8 slide

1. Người dùng & pain: coach, 424/2.478 câu sai; phân biệt bằng chứng và giả thuyết thời gian.
2. Vì sao chọn: 3 hướng; data chat không có câu chữ, làm lại ít; chọn gom theo KC.
3. Giải pháp: code chọn KC, AI chọn can thiệp, số/nguồn từ code, người duyệt.
4. Demo: nhập {"snapshot":"day05"}; case khó tỷ lệ/mẫu nhỏ; publish bị từ chối.
5. Đánh giá thế nào: 24 câu, 4 metric, 6→6→18; dưới chuẩn 80%, chưa có chấm người thứ hai.
6. Chi phí khi dùng thật: 50 phiên; token Qwen; 3 quy mô coach tự ước tính; cloud chỉ thay đơn giá.
7. Kết luận: ITERATE; rule baseline có thể hợp hơn AI ở quyết định có ngưỡng rõ.
8. Một tuần tiếp: kiểm với coach, đo thời gian/learning, so rule với model mạnh hơn.

Đỗ Minh Hoàng phụ trách bài cá nhân và cần đọc/giải thích toàn bộ. Tất cả chuẩn bị muộn sau CP4.
Video media/demo-30s.mp4 và media/demo-backup.mp4 thể hiện lại transcript có timestamp
của lời gọi model thực, không nhận là quay trực tiếp màn hình desktop hoặc đã upload.
''')
    cp={
      1:'''- Nhóm MEO, L3A, Track A; repo đã mở được ẩn danh ngày 28/11.
- TEAMS.md: Đỗ Minh Hoàng (2A202603554), đội trưởng duy nhất; ngoại lệ làm cá nhân cần BTC xem xét.
- Bài toán: Coach chuẩn bị buổi học cần chọn nội dung ôn từ kết quả pre-class tổng hợp;
  có nội dung nhiều người sai lần đầu, thời gian tra của coach chưa đo.
- Lát cắt và Canvas: canvas.md; repo đích trong TEAMS.md.
- Không có biên nhận nộp lúc 17:00 27/11. Bản này là chuẩn bị muộn.''',
      2:f'''- Canvas/spec đã có, kiến trúc trong spec §4.
- Nguồn data thật: evidence/summary.md; không phỏng vấn giả.
- Benchmark hiện 24 câu (vượt mức 10); metric4/data card đầy đủ.
- Chuẩn: {standard}
- Khóa thực tế {lock['created_at']}, SAU hạn 19:30 27/11; không nhận CP2 đúng hạn.
- Có chế độ fake cho khung; lượt mock không được tính là AI thật.
- So CP1: thu hẹp sang coach và chỉ aggregate; không có bản đã nộp để chứng minh lịch sử.''',
      3:f'''- evidence/summary.md: đào data có x/N/% và 5 ví dụ cột gốc.
- 24 câu: 12 thường, 10 khó, 2 từ chối; 12 từ aggregate thật.
- Video thực đo tại media/demo-30s.mp4; CHƯA có link YouTube/Drive đã upload.
- Lượt 1: {counts[1]}/24 (25%), run ID {runs[1][0]['run_id']}.
- spec §0–§7 đã có. Người thứ hai review5 chưa làm.
- Tạo sau hạn 10:00 28/11, không có biên nhận nộp CP3.''',
      4:f'''- Phòng/zone chưa được cung cấp; repo trong TEAMS.md, branch/gói sạch ở CHECKPOINTS.md.
- 7 hạng mục có bản local: evidence, impact có giả định, thiết kế, AI thật, eval, cost, PDF/video.
- Lượt 1→2: {counts[1]}/24 → {counts[2]}/24; lượt bổ sung 3: {counts[3]}/24 (75%), CHƯA đạt chuẩn80%.
- Chi phí API token local/task: 0 USD, không bao gồm điện/máy/duyệt; cost-estimate.md có ước tính thêm.
- PDF ở demo-slides.pdf; video backup cục bộ media/demo-backup.mp4, chưa upload.
- Thiếu: BTC xác nhận ngoại lệ làm cá nhân, phòng, review5, xác nhận reflection, link video và biên nhận form.
- Mọi lượt đều sau14:30; không được nhận là bản CP4 đúng hạn hoặc đủ điều kiện xét giải.'''}
    for i,text in cp.items():put(f'checkpoints/CP{i}.md',f'# CP{i} — bản chuẩn bị, CHƯA NỘP\n\n'+text)
    put('CHECKPOINTS.md','''
# Trạng thái checkpoint — trung thực theo bằng chứng

Đây là bài được chuẩn bị ngày 28/11/2026 sau 16:30 UTC+7, khi cả 4 hạn checkpoint đã qua.
Không có biên nhận nộp form; tạo file không đồng nghĩa đã nộp. Hạn repo cuối trong đề là23:59.

| Mốc | Đã làm local | Còn thiếu để hoàn tất thật |
|---|---|---|
| CP1 | Repo đích, Track A, bài toán, lát cắt, Canvas 7 | Đã điền Đỗ Minh Hoàng; ngoại lệ làm cá nhân và biên nhận đúng hạn chưa có |
| CP2 | Spec+sơ đồ,24 câu,4 metric,data card,luồng fake/thật | Không có khóa metric đúng hạn CP2; không được lùi timestamp |
| CP3 | Bằng chứng data,5 ví dụ,24 câu,AI thật,lượt1,video local | Upload video/link công khai,biên nhận form; quá hạn |
| CP4 | 3 lượt,50 phiên,chi phí,PDF8 trang,video backup | Phòng/zone,demo thật,link video,form; quá hạn |
| Cuối ngày | Gói nộp sạch, changelog, reflection soạn từ phiên làm việc | Học viên đọc/xác nhận reflection; người thứ hai chấm 5 output |

## Bảy hạng mục

- [x] Bằng chứng pain từ data và5 ví dụ; chỉ khẳng định tín hiệu trong mẫu.
- [x] Bảng impact3 hướng; thời gian/quy mô coach ghi tự ước tính, chưa xác thực.
- [x] Spec và sơ đồ, công cụ, quyền/người duyệt, nguyên tắc G10.
- [x] Prototype gọi Qwen thật, eval/simulate chạy được, trace usage.
- [x] Benchmark24 câu,metric4,3 lượt; chất lượng75% CHƯA đạt80%; review người thứ hai còn thiếu.
- [x] Mô phỏng50 phiên,3 persona,3 quy mô;2 mức giá cloud chỉ là proxy.
- [x] PDF vàvideo local; demo trực tiếp/upload chưa thực hiện.
- [ ] Bonus2 người ngoài nhóm dùng thử: chưa có, không bịa log.

## Việc cần nhóm cung cấp/thực hiện

1. Đã điền Đỗ Minh Hoàng (2A202603554), đội trưởng duy nhất; ngoại lệ quy mô nhóm cần BTC xem xét.
2. Coach/người thứ hai chấm độc lập5 output, ghi kết quả thật vào eval/README.md.
3. Đọc/xác nhận reflection/do-minh-hoang.md soạn từ phiên làm việc; không nhận là đã hiểu bài khi chưa tự kiểm.
4. Cung cấp phòng/zone và link form BTC; file đề hiện để trống link form. Nộp muộn theo hướng dẫn BTC.
5. Video sẽ có bản public trong nhánh GitHub nộp bài. Nếu BTC yêu cầu đúng nền tảng YouTube/Drive,
   học viên cần upload và bổ sung link; phiên này chưa upload lên hai dịch vụ đó.

Các bản nội dung để nhập form ở checkpoints/CP1.md đến CP4.md. Chưa gửi tin cho coach/người khác.
Gói public: dist/K5-Day15-L3A-MEO-submission.zip (không data gốc, .env hay runtime).
Link nhánh, slide và video: docs/submission-links.md; chỉ được nhận là đã public sau khi push thành công.
''')
    put('reflection/README.md','''
# Reflection

do-minh-hoang.md được soạn từ sự kiện và câu trượt có thật, ghi rõ phạm vi AI hỗ trợ.
Đỗ Minh Hoàng cần đọc/xác nhận phản ánh đúng việc mình làm và hiểu, trước khi nộp.
Không nhận là đã tự viết code, phỏng vấn hoặc review những phần chưa thực hiện.
''')
    print('Docs generated from immutable runs; missing human work remains explicit.')

if __name__=='__main__':main()
