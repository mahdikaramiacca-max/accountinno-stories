import sys, pathlib; sys.path.insert(0,'/home/claude/stories/brand')
from brand import *
D=pathlib.Path('/home/claude/stories/coso')
S={}
S[1]=page(f'''
<div class="c" style="top:360px"><span class="strip k" style="font-size:66px;--r:-2deg;{an('pop',0,.3)}">یه نفر، سه تا کار 😬</span></div>
<div class="paper" style="top:530px;right:90px;width:280px;text-align:center;--r:4deg;{an('drop',0,.35)}"><div style="font-size:80px">💵</div><div style="font-size:34px;font-weight:900">پول می‌گیره</div></div>
<div class="paper" style="top:560px;left:400px;width:280px;text-align:center;--r:-2deg;{an('drop',.1,.35)}"><div style="font-size:80px">📒</div><div style="font-size:34px;font-weight:900">ثبت می‌کنه</div></div>
<div class="paper" style="top:530px;left:90px;width:280px;text-align:center;--r:-5deg;{an('drop',.2,.35)}"><div style="font-size:80px">🔍</div><div style="font-size:34px;font-weight:900">مغایرت می‌گیره</div></div>
{bob('person_juggling_3d_default',430,830,230,.4,0)}
<div class="c" style="top:1110px"><span class="strip y" style="font-size:70px;--r:1.5deg;{an('slideIn',.9)}">کدوم قفل بازه؟</span></div>
{e3('unlocked',120,1070,150,1.2,-12)}
<div class="c" style="top:1270px"><span class="strip" style="font-size:36px;--r:-1deg;{an('slideInL',1.5)}">🅰️ محیط کنترلی &nbsp; 🅱️ فعالیت‌های کنترلی &nbsp; 🅲 نظارت</span></div>
<div class="c" style="top:1420px"><span class="strip" style="font-size:28px;color:#6b4bd1;{an('pop',2.6,.3)}">✅ جواب کوییز دیروز: انحراف مقدار ({fa(10)}٪ مصرف بیشتر)</span></div>
''','COSO','💡 مثال فرضی')
bricks=[('🏛️','محیط کنترلی','پایه: فرهنگ و صداقت مدیریت','#141414','#fff'),('⚠️','ارزیابی ریسک','چی ممکنه خراب بشه؟','#E08A00','#141414'),('🔐','فعالیت‌های کنترلی','قفل‌ها: تأیید، تفکیک وظایف، مغایرت‌گیری','#E5383B','#fff'),('📣','اطلاعات و ارتباطات','کی، چی رو، کِی بدونه','#1E9E62','#fff'),('🔍','نظارت','قفل‌ها هنوز کار می‌کنن؟','#FFD21F','#141414')]
rows=''.join(f'<div style="background:{bg};color:{fg};margin:10px 0;padding:18px 26px;display:flex;align-items:center;gap:20px;box-shadow:0 8px 14px rgba(0,0,0,.15);{an("slideIn" if i%2 else "slideInL",.3+i*.35,.4)}"><span style="font-size:56px">{ic}</span><div><div style="font-size:42px;font-weight:900">{t}</div><div style="font-size:28px;font-weight:700;opacity:.85">{s}</div></div></div>' for i,(ic,t,s,bg,fg) in enumerate(reversed(bricks)))
S[2]=page(f'''
<div class="c" style="top:350px"><span class="strip k" style="font-size:58px;--r:-1.5deg;{an('pop',0,.3)}">کنترل داخلی = یه خونه با ۵ لایه</span></div>
<div class="paper" style="top:490px;left:70px;right:70px;padding:26px 30px;--r:.5deg;{an('drop',.1,.4)}"><div class="tape" style="top:-24px;right:90px;transform:rotate(4deg)"></div>
 {rows}
 <div style="text-align:center;margin-top:8px;font-size:26px;color:#666;font-weight:700">از پایین به بالا · چارچوب <span class="ltr">COSO 2013</span> · ۱۷ اصل زیر این ۵ جزء</div></div>
{e3('house',820,400,170,.2,8)}
''','COSO','📗 چارچوب حرفه‌ای')
S[3]=page(f'''
<div class="c" style="top:350px"><span class="strip k" style="font-size:60px;--r:1.5deg;{an('pop',0,.3)}">جواب: 🅱️ فعالیت‌های کنترلی</span></div>
<div class="paper" style="top:500px;left:90px;right:90px;text-align:center;--r:-1deg;{an('drop',.2,.4)}"><div class="tape" style="top:-24px;left:100px;transform:rotate(-5deg)"></div>
 <div style="font-size:40px;font-weight:800;line-height:1.7">قفلی که بازه اسمش <b style="color:#E5383B">تفکیک وظایف</b>ه:<br>کسی که پول می‌گیره نباید ثبتش کنه<br>و خودش هم مغایرت‌گیری کنه</div></div>
<div style="position:absolute;top:900px;left:70px;right:70px;display:flex;gap:24px;direction:rtl">
 <div class="paper" style="position:relative;flex:1;text-align:center;--r:3deg;{an('drop',1.2,.35)}"><div style="font-size:70px">💵</div><div style="font-size:30px;font-weight:900">صندوقدار</div></div>
 <div class="paper" style="position:relative;flex:1;text-align:center;--r:-2deg;{an('drop',1.5,.35)}"><div style="font-size:70px">📒</div><div style="font-size:30px;font-weight:900">حسابدار</div></div>
 <div class="paper" style="position:relative;flex:1;text-align:center;--r:2deg;{an('drop',1.8,.35)}"><div style="font-size:70px">🔍</div><div style="font-size:30px;font-weight:900">یه نفر سوم</div></div>
</div>
{bob('locked',460,1160,160,2.3,0)}
<div class="c" style="top:1360px"><span class="stamp" style="font-size:52px;animation:stampIn .4s 2800ms both">سه کار = سه نفر</span></div>
''','COSO','📗 چارچوب حرفه‌ای · مثال فرضی')
S[4]=page(f'''
<div class="c" style="top:350px"><span class="strip k" style="font-size:54px;--r:-2deg;{an('pop',0,.3)}">اسکرین‌شات بگیر</span></div>
{e3('pushpin',150,330,120,.2,-15)}
<div class="paper" style="top:500px;left:80px;right:80px;--r:1deg;{an('drop',.1,.4)}"><div class="tape" style="top:-24px;left:90px;transform:rotate(-6deg)"></div><div class="tape" style="top:-24px;right:90px;transform:rotate(5deg)"></div>
 <div style="font-size:42px;font-weight:900;text-align:center;margin-bottom:10px">۵ جزء کنترل داخلی <span class="ltr">(COSO)</span></div>
 <div style="font-size:34px;font-weight:700;line-height:1.9">۱. محیط کنترلی<br>۲. ارزیابی ریسک<br>۳. فعالیت‌های کنترلی<br>۴. اطلاعات و ارتباطات<br>۵. نظارت</div></div>
<div class="paper" style="top:1110px;left:110px;right:110px;text-align:center;--r:-1.5deg;{an('drop',.8,.45)}"><div style="font-size:34px;font-weight:900;line-height:1.6">🧠 کوییز: مدیرعامل خودش کنترل‌ها رو دور می‌زنه و کسی جرئت نمی‌کنه چیزی بگه. کدوم جزء ضعیفه؟</div><div style="font-size:32px;font-weight:800;margin-top:10px">🅰️ محیط کنترلی &nbsp; 🅱️ ارزیابی ریسک &nbsp; 🅲 اطلاعات و ارتباطات</div></div>
<div class="c" style="top:1460px"><span class="strip y" style="font-size:42px;--r:-1deg;{an('slideIn',1.4)}">جواب درست فردا 👀</span></div>
''','COSO','📌 خلاصه')
for k,h in S.items(): (D/f'k{k}.html').write_text(h)
print('ok')
