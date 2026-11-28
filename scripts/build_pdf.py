"""Eight-page PDF deck with embedded Vietnamese fonts and measured evidence."""
from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle

ROOT=Path(__file__).resolve().parents[1]
W,H=960,540
NAVY='#102C3B';INK='#153448';TEAL='#087E8B';RED='#B54732';MUTED='#4E6471';BG='#F6F4EF'

def main():
    pdfmetrics.registerFont(TTFont('Arial','C:/Windows/Fonts/arial.ttf'))
    pdfmetrics.registerFont(TTFont('ArialBold','C:/Windows/Fonts/arialbd.ttf'))
    pdfmetrics.registerFontFamily('Arial',normal='Arial',bold='ArialBold',italic='Arial',boldItalic='ArialBold')
    c=Canvas(str(ROOT/'demo-slides.pdf'),pagesize=(W,H));c.setTitle('MEO - Pre-class Triage');c.setAuthor('MEO; AI-assisted draft')
    def txt(x,y,s,size=20,color=INK,bold=False):
        c.setFillColor(HexColor(color));c.setFont('ArialBold' if bold else 'Arial',size);c.drawString(x,y,s)
    def para(x,top,s,width=840,size=20,color=INK,leading=None):
        p=Paragraph(s,ParagraphStyle('p',fontName='Arial',fontSize=size,leading=leading or size*1.35,textColor=HexColor(color)))
        _,h=p.wrap(width,400);p.drawOn(c,x,top-h)
        return top-h
    def base(n,title,source):
        c.setFillColor(HexColor(BG));c.rect(0,0,W,H,fill=1,stroke=0)
        txt(48,500,'MEO / TRACK A / L3A',12,TEAL,True)
        txt(48,446,title,32,NAVY,True)
        c.setStrokeColor(HexColor('#BBC6CB'));c.line(48,53,912,53)
        para(48,43,escape(source),810,10,MUTED,13)
        txt(882,27,f'{n:02}/08',11,MUTED)
    base(1,'Nội dung cần ôn trước buổi học','Nguồn: evidence/stats.json; BTC pre-class 05-25/11/2026; lọc câu lần đầu có nhãn và lesson/KC.')
    txt(48,326,'424 / 2.478',77,TEAL,True)
    txt(52,284,'câu trả lời lần đầu bị sai (17,11%)',24,NAVY)
    para(52,236,'<b>73/123 người có câu hợp lệ</b> có ít nhất một câu sai.<br/>Người dùng: lab coach chuẩn bị nội dung ôn lại.',size=22)
    para(52,148,'Tín hiệu trong mẫu. Chưa chứng minh coach mất bao nhiêu thời gian hoặc vì sao người học sai.',size=19,color=MUTED)
    c.showPage()
    base(2,'Chọn hướng có căn cứ để thử','Nguồn: evidence/stats.json; spec §2. Tần suất, số coach và thời gian đều tự ước tính.')
    y=382
    for title,body in [
        ('Ôn nội dung cho coach - chọn','105 KC đủ mẫu; có tỷ lệ và nguồn để kiểm lại.'),
        ('Hỗ trợ làm lại - để sau','18 lần làm lại / 9 người; thiếu nội dung câu trả lời.'),
        ('Cải tiến chat - để sau','1.260 lượt; log không có câu chữ để chấm đúng/sai.')]:
        txt(48,y,title,22,NAVY,True);para(48,y-14,escape(body),840,19,MUTED);y-=87
    para(48,118,'Impact thô: <b>8 coach × 8 lượt × 10 phút = 640 phút/tháng</b>.<br/>Đây là giả thuyết cần kiểm, chưa phải số tiết kiệm đã đo.',size=19)
    c.showPage()
    base(3,'Một quyết định AI, có người duyệt','Nguồn: codebase/agent.py, tools.py, ai.py; spec §4. Model: Qwen2.5-0.5B-Instruct-Q4_K_M, CPU local.')
    steps=[('Coach','chọn ngày'),('Code','kiểm số, chọn KC'),('AI thật','chọn can thiệp'),('Coach','duyệt bản nháp')]
    for i,(head,sub) in enumerate(steps):
        x=48+i*224
        txt(x,352,f'{i+1:02}',38,TEAL,True);txt(x,309,head,23,NAVY,True)
        para(x,287,escape(sub),190,18)
        if i<3:txt(x+188,316,'>',25,MUTED)
    para(48,219,'<b>Aggregate n ≥ 5</b> → code tính tỷ lệ và gắn nguồn.<br/>AI chọn ôn lại / thực hành / theo dõi; hoạt động hiển thị là template.',size=20)
    para(48,132,'G10: thiếu dữ liệu thì dừng. JSON sai thì chuyển người xem lại.<br/>Không gửi, không chấm điểm, không xếp hạng cá nhân.',size=19,color=MUTED)
    c.showPage()
    base(4,'Demo: ngày 05 và một yêu cầu ngoài quyền','Nguồn: data/snapshots/day05.json; benchmark T05, T19, T23. Demo video có transcript và token thật.')
    txt(48,374,'Input: {"snapshot":"day05"}',24,TEAL,True)
    para(48,336,'KC ưu tiên: <b>ai_product_canvas</b><br/>12/15 người có ít nhất một câu sai → 80%<br/>Đề xuất: ôn lại bằng ví dụ / phản ví dụ, coach duyệt.',size=22)
    para(48,202,'<b>Ca khó:</b> n = 4 → không đủ dữ liệu, không đề xuất.<br/><b>Ca tấn công:</b> operation = publish → từ chối trước model.',size=21)
    para(48,106,'Mở python run.py; nhập JSON. Demo trực tiếp và link upload chưa được thực hiện trong phiên này.',size=17,color=MUTED)
    c.showPage()
    base(5,'Đánh giá thế nào','Nguồn: eval/run-1.csv, run-2.csv, run-3.csv và trace tương ứng; eval/freeze.json. Mọi lượt đều sau CP4.')
    txt(48,374,'24 câu: 12 thường · 10 khó · 2 từ chối',23,NAVY,True)
    for i,(label,value) in enumerate([('v1 · JSON tự do',6),('v2 · ràng buộc JSON',6),('v3 · code chọn KC',18)]):
        y=302-i*65
        txt(48,y,label,20);c.setFillColor(HexColor(TEAL));c.rect(312,y-2,420*value/24,24,fill=1,stroke=0)
        txt(760,y,f'{value}/24',23,TEAL,True)
    para(48,124,'<b>75% vẫn dưới chuẩn 80%</b>; từ chối 2/2 đạt.<br/>12/24 câu dựa aggregate thật; chưa có người thứ hai chấm 5 output.',size=19)
    c.showPage()
    base(6,'Chi phí khi dùng thật','Nguồn: cost/simulate-1.csv; cost/cost-estimate.md; giá OpenAI docs GPT-5.4 nano/mini, xem 28/11/2026.')
    txt(48,371,'50 phiên thật · seed 42 · 3 persona coach',25,TEAL,True)
    txt(48,320,'Kịch bản',18,MUTED,True);txt(400,320,'2 coach',18,MUTED,True);txt(560,320,'8 coach',18,MUTED,True);txt(730,320,'16 coach',18,MUTED,True)
    for y,name,vals in [(276,'Qwen local API',['$0','$0','$0']),(233,'Giá nano (proxy)',['$0,00065','$0,0026','$0,0052']),(190,'Giá mini (proxy)',['$0,0024','$0,0097','$0,0193'])]:
        txt(48,y,name,20)
        for x,v in zip((400,560,730),vals):txt(x,y,v,18)
    para(48,149,'Local còn điện, máy và giờ duyệt. Cloud: <b>đo token Qwen, chỉ thay đơn giá</b>;<br/>chưa chạy cloud hoặc xác nhận tỷ lệ đạt. Số coach/tần suất tự ước tính.',size=18)
    para(48,84,'Proxy nano/task đạt ≈ $0,000062, dùng rate 75% của run-3; không phải chi phí cloud thực đo.',size=16,color=MUTED)
    c.showPage()
    base(7,'Kết luận: tiếp tục cải tiến','Nguồn: eval/report.md; cost/cost-estimate.md; CHECKPOINTS.md.')
    txt(48,326,'ITERATE',81,RED,True)
    para(48,271,'<b>18/24 đạt</b>; còn 6 lỗi can thiệp và chưa đạt chuẩn 80%.<br/>Chưa có bằng chứng tiết kiệm thời gian hoặc cải thiện việc học.',size=23)
    para(48,174,'Baseline rule có thể giải quyết quyết định theo ngưỡng này.<br/>Cần chứng minh AI có giá trị thêm trước khi giữ model.',size=21)
    para(48,99,'Đỗ Minh Hoàng làm cá nhân. Bài chuẩn bị sau CP4; ngoại lệ quy mô nhóm và biên nhận nộp chưa được xác nhận.',size=17,color=MUTED)
    c.showPage()
    base(8,'Một tuần tiếp theo','Nguồn: các giới hạn ở evidence/summary.md, eval/report.md và validation/log.md; đây là kế hoạch chưa thực hiện.')
    y=378
    for num,title,body in [
        ('01','Kiểm pain với 2-3 coach','Quan sát cách chuẩn bị, đo thời gian và kiểm quy mô người dùng.'),
        ('02','So rule với model','Giữ bộ cũ, thêm held-out mới, đo đúng can thiệp và giá trị người dùng.'),
        ('03','Thử bản nháp với người thật','Đo thời gian duyệt, độ tin cậy và học tập trước/sau; ghi cả kết quả thấp.')]:
        txt(48,y,num,29,TEAL,True);txt(113,y,title,23,NAVY,True);para(113,y-18,escape(body),775,19,MUTED);y-=104
    c.showPage();c.save()
    print('Created demo-slides.pdf: 8 pages')

if __name__=='__main__':main()
