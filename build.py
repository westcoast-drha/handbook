"""Tạo trang chính và các trang hướng dẫn. Chạy: python3 build.py
Thêm hướng dẫn mới: thêm một mục vào GUIDES. **chữ** là in đậm. Mục có 'call' được tô nổi bật."""
import re, os, html
SIGN = {'vi': 'Bác sĩ T.T.Ha', 'en': 'Dr. T.T.Ha'}  # tên ký cuối mọi bài
GUIDES = [{
 'slug': 'filling',
 'vi': {'title': 'Hướng dẫn chăm sóc sau khi trám răng', 'short': 'Trám răng', 'sub': 'Composite / Inlay-onlay sứ',
  'intro': ['Răng bạn vừa được điều trị vẫn còn tủy sống (mạch máu và thần kinh bên trong răng), nên cần một thời gian để thích nghi và ổn định trở lại. Đặc biệt với những lỗ sâu lớn nằm sát tủy, răng sẽ nhạy cảm hơn và cần thời gian phục hồi lâu hơn so với các lỗ sâu nông.', 'Vui lòng tuân thủ các hướng dẫn dưới đây để bảo vệ miếng trám và giúp răng phục hồi tốt nhất.'],
  'sections': [
   ('Trong những giờ đầu tiên, sau gây tê tại chỗ', ['**Tránh ăn nhai, uống đồ nóng khi thuốc tê vẫn còn tác dụng** để tránh chấn thương do cắn vào mô mềm hoặc bị bỏng niêm mạc miệng.', '**Đối với trẻ em** – Phụ huynh vui lòng trông bé, không để bé cắn môi, má, lưỡi khi còn tê.']),
   ('Kiểm tra khớp cắn', ['Khi còn tê, bạn sẽ khó cảm nhận chính xác độ cao thấp của miếng trám, dù bác sĩ đã kiểm tra kỹ khớp cắn nhiều lần vào cuối buổi điều trị.', 'Do đó, khi thuốc tê hết tác dụng, hãy cắn nhẹ hai hàm lại và để ý xem răng vừa điều trị có bị cộm, vướng hoặc chạm sớm so với răng khác không.', 'Nếu có, hãy liên hệ phòng khám để được điều chỉnh khớp cắn. Miếng trám composite hoặc miếng trám sứ hơi cao sẽ không tự mòn đi (đặc biệt sứ càng khó mòn) và có thể gây đau khi nhai, viêm tủy, tổn thương dây chằng quanh răng hoặc nứt vỡ miếng trám nếu tiếp tục nhai lên đó.']),
   ('Ăn nhai và bảo vệ miếng trám', ['**Trong 24 giờ đầu** – Tránh nhai trực tiếp lực mạnh lên răng vừa điều trị để mô răng và miếng trám được ổn định.', '**Bảo vệ lâu dài** – Như với răng thật, bạn nên hạn chế tối đa các món quá cứng như nhai hạt cứng, kẹo cứng, nhai đá viên, đồ quá dai và các thói quen xấu (cắn xé bao bì, mở nắp chai, cắn bút) để tránh nứt mẻ, bong sút hoặc quá tải cho miếng trám.', '**Nghiến răng** – Nếu bạn hay nghiến hoặc siết chặt răng, hãy báo bác sĩ để được tư vấn máng nhai bảo vệ.']),
   ('Cảm giác thường gặp và cách xử trí', ['**Ê buốt nhẹ** – Răng còn tủy sống thường có cảm giác nhạy cảm hoặc ê buốt nhẹ với đồ lạnh, nóng, chua ngọt sau điều trị. Mức độ và thời gian ê buốt sẽ tùy thuộc vào độ sâu của lỗ sâu. Lỗ sâu càng lớn và càng sát tủy thì tủy răng càng dễ nhạy cảm, cần từ vài ngày đến vài tuần để dần dịu lại và ổn định. Ê nhẹ rồi giảm dần là bình thường. Trong thời gian này, nếu bạn cảm thấy răng ê buốt nhẹ thì nên tạm thời tránh thức ăn, đồ uống có nhiệt độ quá nóng hoặc quá lạnh để giảm kích thích lên răng.', '**Khó chịu tại vùng nướu được gây tê** – Nướu quanh răng trám có thể hơi ê ẩm nhẹ. Mô mềm có thể bị căng tức, rát nhẹ hoặc xuất hiện một vết loét nhỏ (tương tự nhiệt miệng) trong vài ngày đầu. Tình trạng này thường tự lành trong 1–2 tuần. Bạn có thể súc miệng nhẹ nhàng bằng nước muối ấm (pha 1/2 thìa cà phê muối với khoảng 240 ml nước ấm) để làm dịu và giúp nướu nhanh hồi phục. Nếu sau 2 tuần vết loét vẫn chưa lành, vui lòng liên hệ phòng khám để bác sĩ kiểm tra lại.', '**Cảm giác lạ ở lưỡi** – Miếng trám mới có thể có hình dạng hơi khác một chút so với hình dạng cũ của răng, nên khi rà lưỡi bạn có thể thấy hơi lạ. Đây là điều bình thường, lưỡi sẽ quen dần sau vài ngày. Nếu miếng trám bị nhám hoặc sắc cạnh, hãy liên hệ phòng khám để được điều chỉnh.', '**Giảm đau** – Răng có thể hơi thốn khi nhai trong vài ngày đầu. Nếu khó chịu, bạn có thể dùng thuốc giảm đau không kê đơn như Ibuprofen hoặc Acetaminophen (Paracetamol) theo liều ghi trên nhãn trong vài ngày. Nếu sau 1 tuần vẫn không cải thiện, vui lòng liên hệ phòng khám để bác sĩ kiểm tra lại.']),
   ('Vệ sinh răng miệng hằng ngày', ['**Chải răng** – Vẫn duy trì chải răng đều đặn 2 lần/ngày bằng bàn chải lông mềm và kem đánh răng có fluoride. Chải nhẹ nhàng quanh khu vực vừa điều trị nếu nướu còn nhạy cảm.', '**Dùng chỉ nha khoa** – Tiếp tục làm sạch kẽ răng mỗi ngày. Đưa chỉ nhẹ nhàng, không giật mạnh tại kẽ răng có miếng trám/miếng trám sứ.']),
   ('Khi nào cần liên hệ ngay với bác sĩ?', ['Đau nhức dữ dội, đau tự phát (đặc biệt về đêm) hoặc không giảm khi dùng thuốc giảm đau.', 'Ê buốt không giảm sau 1 tuần, ngày càng nặng hơn, hoặc mỗi lần ăn uống nóng/lạnh xong vẫn còn đau kéo dài.', 'Khớp cắn cộm vướng không hết, cạnh miếng trám sắc nhọn làm rát lưỡi/má, hoặc bị lỏng, sứt mẻ, bong ra.', 'Sưng nướu, sưng mặt hoặc xuất hiện dịch/mủ quanh vùng răng điều trị.'], 'call')],
  'note': ('Lưu ý với lỗ sâu sát tủy', 'Với lỗ sâu lớn sát tủy, bác sĩ đã cố gắng bảo tồn tủy răng bằng thủ thuật che tủy (đặt vật liệu bảo vệ tủy trực tiếp hoặc gián tiếp). Tuy vậy, một số răng về sau vẫn có thể bị viêm tủy không hồi phục (đau dữ dội hoặc đau âm ỉ kéo dài) hoặc hoại tử tủy (có thể không đau, hoặc sưng, nổi mụn mủ ở nướu), và khi đó cần điều trị tủy. Vui lòng tái khám đúng hẹn, kể cả khi răng không đau, để bác sĩ kiểm tra và phát hiện sớm.')},
 'en': {'title': 'Care instructions after a dental filling', 'short': 'Dental filling', 'sub': 'Composite / Ceramic inlay-onlay',
  'intro': ['Your newly treated tooth still has a vital pulp (the blood vessels and nerve inside the tooth), so it needs some time to adapt and settle down. In particular, teeth with deep cavities close to the pulp are more sensitive and take longer to recover than teeth with shallow cavities.', 'Please follow the instructions below to protect your filling and help your tooth recover as well as possible.'],
  'sections': [
   ('In the first few hours, after local anaesthesia', ['**Do not chew food or have hot drinks while you are still numb**, to avoid injuring yourself by biting the soft tissues or burning the mucous membrane in your mouth.', '**For children** – Parents, please keep an eye on your child and do not let them bite their lips, cheeks or tongue while they are still numb.']),
   ('Check your bite', ['While you are still numb, it is hard to judge the exact height of the filling, even though your dentist has checked your bite carefully several times at the end of the appointment.', 'So once the anaesthetic has worn off, gently close your teeth together and notice whether the treated tooth feels high, gets in the way or touches earlier than the other teeth.', 'If it does, please contact the clinic to have your bite adjusted. A composite or ceramic filling that is slightly high will not wear down by itself (ceramic is especially hard to wear) and may cause pain when chewing, pulpitis, injury to the ligament around the tooth, or a cracked or broken filling if you keep chewing on it.']),
   ('Chewing and protecting your filling', ['**First 24 hours** – Avoid chewing hard directly on the newly filled tooth, so that the tooth and the filling can settle.', '**Long-term protection** – As with natural teeth, avoid very hard foods as much as possible, such as hard nuts, hard candy or chewing ice cubes, as well as very tough foods and bad habits (tearing packages, opening bottle caps or biting pens with your teeth), to prevent chipping, loosening or overloading of the filling.', '**Teeth grinding** – If you often grind or clench your teeth, please tell your dentist so they can advise you about a protective night guard.']),
   ('Common sensations and what to do', ['**Mild sensitivity** – After treatment, a tooth with a vital pulp is often sensitive to cold, hot, sour or sweet foods. How sensitive the tooth is, and for how long, depends on how deep the cavity was. The larger the cavity and the closer it is to the pulp, the more sensitive the pulp will be, and it may take from a few days to a few weeks to gradually calm down and settle. Mild sensitivity that slowly fades is normal. During this time, if your tooth feels slightly sensitive, please avoid very hot or very cold food and drinks for a while to reduce irritation to the tooth.', '**Discomfort in the numbed gum area** – The gum around the filled tooth may feel slightly sore. The soft tissue may feel tight, sting slightly or develop a small ulcer (similar to an aphthous ulcer) in the first few days. This usually heals by itself within 1–2 weeks. You can rinse gently with warm salt water (1/2 teaspoon of salt in about 240 ml of warm water) to soothe the gum and help it heal faster. If the ulcer has not healed after 2 weeks, please contact the clinic so the dentist can check it.', '**Unusual feeling on the tongue** – The shape of your new filling may be slightly different from the original shape of your tooth, so it may feel a little strange when you run your tongue over it. This is normal, and your tongue will get used to it after a few days. If the filling feels rough or sharp, please contact the clinic to have it adjusted.', '**Pain relief** – Your tooth may feel slightly sore when you chew for the first few days. If it is uncomfortable, you can take an over-the-counter pain reliever such as Ibuprofen or Acetaminophen (Paracetamol) for a few days, following the dose on the label. If the soreness has not improved after 1 week, please contact the clinic so the dentist can check it.']),
   ('Daily oral hygiene', ['**Brushing** – Keep brushing twice a day with a soft toothbrush and fluoride toothpaste. Brush gently around the treated area if the gum is still sensitive.', '**Flossing** – Keep cleaning between your teeth every day. Slide the floss in gently and do not snap it hard where there is a composite or ceramic filling.']),
   ('When should you contact your dentist right away?', ['Severe pain, pain that starts by itself (especially at night), or pain that does not ease with pain relievers.', 'Sensitivity that has not improved after 1 week, is getting worse, or pain that lingers each time after hot or cold food or drinks.', 'A bite that still feels high, a sharp filling edge that irritates your tongue or cheek, or a filling that is loose, chipped or has come off.', 'Swelling of the gum or face, or fluid or pus around the treated tooth.'], 'call')],
  'note': ('Note on deep cavities close to the pulp', 'For deep cavities close to the pulp, your dentist has tried to preserve the pulp with a pulp-capping procedure (placing a material that protects the pulp, directly or indirectly). However, some teeth may still develop irreversible pulpitis later (severe pain, or a dull ache that persists) or pulp necrosis (there may be no pain, or there may be swelling or a pus-filled bump on the gum), and root canal treatment will then be needed. Please come to your check-ups as scheduled, even if the tooth does not hurt, so the dentist can examine it and find any problem early.')}}]
HOME = {'vi': ('Hướng dẫn dành cho bệnh nhân', 'Chọn hướng dẫn phù hợp với điều trị của bạn.'),
        'en': ('Guides for patients', 'Choose the guide for your treatment.')}

CSS = '''
:root{color-scheme:light dark;--bg:light-dark(#fdfcfa,#111c28);--ink:light-dark(#26323f,#dfe6ec);--line:light-dark(#d9d3c8,#34475a);--brand:#234c74;--link:light-dark(#234c74,#a3c4e0);--tan:#c9a97f;--soft:light-dark(#f6f3ee,#182634);--pale:light-dark(#e6edf3,#21364a)}
*{box-sizing:border-box;min-width:0}html{scroll-padding-top:16px}
body{margin:0;background:var(--bg);color:var(--ink);font:18px/1.7 "Be Vietnam Pro",system-ui,sans-serif;overflow-x:clip}
.in{width:100%;max-width:1040px;margin:auto}
.bar{background:#fff;padding:14px max(5vw,20px)}
nav{display:flex;align-items:center;justify-content:space-between;gap:16px}
h1,h2,.name{font-family:Lora,Georgia,"Times New Roman",serif;font-weight:500;line-height:1.25;text-wrap:balance}
.name{color:#234c74;font-size:clamp(18px,5.2vw,23px);text-decoration:none;white-space:nowrap}
#lang{display:flex;flex:none;border:1px solid #234c74;border-radius:4px}
#lang button{min-height:44px;border:0;border-radius:3px;padding:4px clamp(10px,3vw,14px);font:600 15px "Be Vietnam Pro",system-ui,sans-serif;background:none;color:#234c74;cursor:pointer}
#lang button[aria-pressed=true]{background:#234c74;color:#fff}
:focus-visible{outline:3px solid var(--link);outline-offset:3px}.bar :focus-visible{outline-color:#234c74}.head :focus-visible{outline-color:#fff}
html[data-l=vi] [data-t=en],html[data-l=en] [data-t=vi]{display:none!important}
h1,h2{margin:0}h1{font-size:clamp(30px,4.4vw,44px)}h2{font-size:clamp(22px,2.5vw,26px);color:var(--link)}
.crumb{padding:4px max(5vw,20px);font-size:15px;border-bottom:1px solid var(--line)}
.crumb a{display:inline-flex;align-items:center;min-height:44px;color:var(--link)}.crumb i{font-style:normal;margin:0 8px;opacity:.6}
.head{background:var(--brand);color:#fff;padding:clamp(30px,4.5vw,52px) max(5vw,20px)}
.head p{margin:8px 0 0}.head a{color:#fff;display:inline-flex;align-items:center;min-height:44px;margin-top:8px}
.page{padding:clamp(28px,4.5vw,56px) max(5vw,20px) 72px}
.page .lead{max-width:62ch;margin:0 0 28px}
.go{display:flex;align-items:center;gap:18px;background:var(--soft);border:1px solid var(--line);padding:22px 24px;color:inherit;text-decoration:none;font-weight:600;line-height:1.45}
.go+.go{margin-top:8px}.go span{flex:1}.go small{display:block;font-weight:400;font-size:15px}
.go:after{content:"";flex:none;width:10px;height:10px;border:solid var(--tan);border-width:2px 2px 0 0;transform:rotate(45deg)}
.go:hover{border-color:var(--link);background:var(--pale)}
.doc{max-width:720px;margin:auto}
.doc p{margin:0 0 16px}.doc section{padding-top:28px;margin-top:28px;border-top:1px solid var(--line)}
.doc ul{margin:14px 0 0;padding-left:20px}.doc li+li{margin-top:12px}.doc li::marker{color:var(--tan)}.doc b{font-weight:600}
.doc .call,.doc .note{border:1px solid var(--line);padding:26px 24px}.doc .call{background:var(--pale);margin-top:36px}.doc .note{background:var(--soft)}
.doc .note p{margin:12px 0 0}.doc .sign{font-family:Lora,Georgia,serif;font-size:21px;text-align:right;padding-top:24px}
@media print{#lang,.crumb,.head a{display:none}.head{background:none;color:#000}}
'''
JS = '''{
const root=document.documentElement,set=l=>{root.lang=root.dataset.l=l;document.querySelectorAll('#lang button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.l===l))};
document.getElementById('lang').onclick=e=>{const l=e.target.dataset.l;if(!l)return;set(l);try{localStorage.setItem('smile-lang',l)}catch{}};
let l=/^vi/i.test(navigator.language)?'vi':'en';try{l=localStorage.getItem('smile-lang')||l}catch{}
set(l==='en'?'en':'vi');
}'''
fmt = lambda s: re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', html.escape(s, quote=False))
both = lambda f: ''.join(f(l) for l in ('vi', 'en'))

def page(title, desc, body, up):
    return f'''<!DOCTYPE html>
<html lang="vi" data-l="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600&family=Lora:wght@500&display=swap">
<style>{CSS}</style>
</head>
<body>
<div class="bar"><nav class="in"><a class="name" href="{up}">Patient’s Handbook</a><span id="lang" role="group" aria-label="Language / Ngôn ngữ"><button data-l="en" lang="en" aria-label="English">ENG</button><button data-l="vi" lang="vi" aria-label="Tiếng Việt">VIE</button></span></nav></div>
{body}
<script>
{JS}
</script>
</body>
</html>
'''

def article(g, l):
    d = g[l]; out = f'<article class="doc" lang="{l}" data-t="{l}">' + ''.join(f'<p>{fmt(p)}</p>' for p in d['intro'])
    for h, items, *k in d['sections']:
        out += f'<section{f" class=call id=call-{l}" if k else ""}><h2>{fmt(h)}</h2><ul>' + ''.join(f'<li>{fmt(i)}</li>' for i in items) + '</ul></section>'
    return out + f'<section class="note"><h2>{fmt(d["note"][0])}</h2><p>{fmt(d["note"][1])}</p></section><p class="sign">{SIGN[l]}</p></article>'

for g in GUIDES:
    jump = {'vi': 'Khi nào cần liên hệ ngay?', 'en': 'When to contact us right away'}
    head = both(lambda l: f'<div class="in" lang="{l}" data-t="{l}"><h1>{g[l]["title"]}</h1><p>{g[l]["sub"]}</p><a href="#call-{l}">{jump[l]}</a></div>')
    crumb = both(lambda l: f'<span lang="{l}" data-t="{l}"><a href="../">{HOME[l][0]}</a><i>›</i>{g[l]["short"]}</span>')
    os.makedirs(g['slug'], exist_ok=True)
    open(g['slug'] + '/index.html', 'w', encoding='utf-8').write(page(f'{g["en"]["title"]} | {g["vi"]["title"]}', f'{g["vi"]["title"]}. {g["en"]["title"]}.', f'<div class="crumb"><div class="in">{crumb}</div></div>\n<header class="head">{head}</header>\n<main class="page">' + both(lambda l: article(g, l)) + '</main>', '../'))

links = lambda l: ''.join(f'<a class="go" href="{g["slug"]}/"><span>{g[l]["title"]}<small>{g[l]["sub"]}</small></span></a>' for g in GUIDES)
head = both(lambda l: f'<div class="in" lang="{l}" data-t="{l}"><h1>{HOME[l][0]}</h1></div>')
body = both(lambda l: f'<div class="in" lang="{l}" data-t="{l}"><p class="lead">{HOME[l][1]}</p>{links(l)}</div>')
open('index.html', 'w', encoding='utf-8').write(page('Patient’s Handbook', 'Hướng dẫn dành cho bệnh nhân. Guides for patients.', f'<header class="head">{head}</header>\n<main class="page">{body}</main>', './'))
