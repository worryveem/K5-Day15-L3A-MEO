# Chi phí khi dùng thật

## 1. Đầu vào

- Persona: `cost/personas.yaml`; ba kiểu coach với share 0,5/0,3/0,2 và 4/8/16 phiên/tháng; một lượt hỏi/phiên. Các giá trị này là **tự ước tính**.
- Quy mô thấp/cơ sở/cao: **2/8/16 coach, tự ước tính**, chưa có nguồn xác nhận số coach thực tế.
- Token đo trên **Qwen2.5-0.5B-Instruct-Q4_K_M**, cấu hình v3; tỷ lệ đạt dùng cho bảng chính là **6/24 = 25%, lượt 2**, đúng model như yêu cầu rubric.
- Giá USD/triệu token vào/ra: Qwen local 0/0 phí API; GPT-5.4 nano 0,20/1,25; GPT-5.4 mini 0,75/4,50.
- Nguồn giá, xem 28/11/2026: [nano](https://developers.openai.com/api/docs/models/gpt-5.4-nano), [mini](https://developers.openai.com/api/docs/models/gpt-5.4-mini). Nguồn model local: [Qwen GGUF](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF).

## 2. Kết quả mô phỏng

Lệnh: `python run.py simulate --rate-from eval/run-2.csv`.
File `cost/simulate-2.csv`: **50 phiên, seed 42**,
45 phiên gọi model; 5 phiên trả kết quả từ bước kiểm dữ liệu; không lỗi kỹ thuật.
Token lấy trực tiếp từ usage API, log trong `traces/simulate-2.jsonl`;
bảng tự sinh tại `cost/simulate-2-summary.md` dùng đúng tỷ lệ lượt 2 (25%).

| Model / đơn giá | USD/phiên | USD/task thành công | USD/tháng thấp | USD/tháng cơ sở | USD/tháng cao | USD/người/tháng cơ sở |
|---|---:|---:|---:|---:|---:|---:|
| Qwen local (API token) | $0.00000000 | $0.00000000 | $0.00000000 | $0.00000000 | $0.00000000 | $0.00000000 |
| GPT-5.4 nano (quy đổi giá) | $0.00004672 | $0.00018688 | $0.00065108 | $0.00260431 | $0.00520862 | $0.00032554 |
| GPT-5.4 mini (quy đổi giá) | $0.00017343 | $0.00069372 | $0.00241699 | $0.00966794 | $0.01933589 | $0.00120849 |

Chi phí phiên = (token vào × giá vào + token ra × giá ra)/1.000.000.
Chi phí/task thành công = chi phí trung bình mỗi phiên / **0,25**.
Chi phí tháng = số coach × tỷ lệ persona × phiên/tháng × chi phí phiên của persona, cộng các persona.

Giới hạn: token đo bằng cấu hình v3, tỷ lệ 25% lấy từ v2 cùng model; đây là phép quy đổi,
không phải đo thành công của cấu hình v3 trong sản xuất. Hai dòng cloud chỉ thay đơn giá
trên token Qwen, chưa chạy cloud hoặc biết tỷ lệ đạt/token thực của các model đó.
Phí API local bằng 0 không có nghĩa toàn bộ chi phí vận hành bằng 0.

## 3. So với impact

Impact trong `spec.md` §2: 8 lượt × 10 phút = **80 phút/coach/tháng, tự ước tính**.
Chi phí cơ sở/người/tháng theo bảng; chưa đổi phút thành tiền vì chưa có đơn giá công.
Kết luận: **ITERATE** — cần kiểm pain, thời gian tiết kiệm và độ đúng trước khi triển khai.

Bảng tự sinh `simulate-1-summary.md` và slide hiện dùng tỷ lệ lượt bổ sung 3 là 75%;
giữ nguyên số đã sinh. Khi dùng tỷ lệ này, chi phí/task bằng 1/3 bảng chính; chi phí tháng không đổi.
