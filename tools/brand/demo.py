import sys; sys.path.insert(0,'/home/claude/stories/brand')
from brand import *
D=pathlib.Path('/home/claude/stories/brand/demo')
T={}
T['T1_hook']=page(f'''
<div class="c" style="top:360px"><span class="strip k" style="font-size:72px;--r:-2deg;{an('pop',0,.3)}">[تیتر قلاب: عدد/سؤال/تضاد]</span></div>
<div class="paper" style="top:540px;right:110px;width:390px;text-align:center;--r:3deg;{an('drop',0,.4)}"><div class="tape" style="top:-24px;left:110px;transform:rotate(-5deg)"></div><div style="font-size:36px;font-weight:800">برچسب الف</div><div style="font-size:150px;font-weight:900;line-height:1.1">{fa(100)}</div></div>
<div class="paper" style="top:610px;left:110px;width:390px;text-align:center;--r:-4deg;{an('drop',.15,.4)}"><div class="tape" style="top:-24px;left:120px;transform:rotate(6deg)"></div><div style="font-size:36px;font-weight:800">برچسب ب</div><div style="font-size:150px;font-weight:900;line-height:1.1;color:#E5383B">{fa(130)}</div></div>
{e3('collision',50,520,170,.3,-10)}
<div class="c" style="top:1010px"><span class="stamp" style="font-size:76px;animation:stampIn .4s 500ms both">[مهر]</span></div>
<div class="c" style="top:1200px"><span class="strip y" style="font-size:70px;--r:1.5deg;{an('slideIn',.8)}">[سؤال قلاب]؟</span></div>
{bob('detective_3d_default',90,1150,170,1.1,8)}
<div class="c" style="top:1370px"><span class="strip" style="font-size:40px;--r:-1deg;{an('slideInL',1.3)}">🅰️ گزینه &nbsp;یا&nbsp; 🅱️ گزینه</span></div>
<div class="c" style="top:1490px"><span class="strip" style="font-size:28px;color:#6b4bd1;{an('pop',1.6,.3)}">✅ جواب کوییز دیروز: ...</span></div>
''','T1 قلاب','💡 مثال فرضی')
T['T2_chart']=page(f'''
<div class="c" style="top:350px"><span class="strip k" style="font-size:60px;--r:-1.5deg;{an('pop',0,.3)}">[عنوان مفهوم]</span></div>
<div class="paper" style="top:500px;left:70px;right:70px;height:760px;--r:1deg;{an('drop',.1,.4)}"><div class="tape" style="top:-24px;right:90px;transform:rotate(4deg)"></div>
 {pair_chart('مقدار الف',100,fa(100),'مقدار ب',125,fa(125),'#E5383B',.3,500)}
 <div style="position:absolute;left:0;right:0;bottom:24px;text-align:center;font-size:28px;color:#666;font-weight:700">[واحد]</div></div>
<div class="paper" style="top:1300px;left:110px;right:110px;text-align:center;--r:-2deg;{an('drop',1.2,.45)}"><div style="font-size:34px;font-weight:800">[فرمول کوتاه]</div><div style="font-size:76px;font-weight:900;color:#E5383B;line-height:1.3">= [نتیجه]</div></div>
{e3('money_with_wings',830,1220,160,1.5,-12)}
''','T2 نمودار','📘 آموزشی · مثال فرضی')
T['T3_card']=page(f'''
<div class="c" style="top:350px"><span class="strip k" style="font-size:54px;--r:-2deg;{an('pop',0,.3)}">اسکرین‌شات بگیر</span></div>
{e3('pushpin',150,330,120,.2,-15)}
<div class="paper" style="top:500px;left:80px;right:80px;--r:1deg;{an('drop',.1,.4)}"><div class="tape" style="top:-24px;left:90px;transform:rotate(-6deg)"></div><div class="tape" style="top:-24px;right:90px;transform:rotate(5deg)"></div>
 <div style="font-size:44px;font-weight:900;text-align:center;margin-bottom:14px">[عنوان خلاصه]</div>
 <div style="font-size:33px;font-weight:700;line-height:2">• [فرمول/نکته ۱]<br>• [فرمول/نکته ۲]</div>
 <div style="text-align:center;margin-top:16px"><span style="background:#FFD21F;font-size:32px;font-weight:900;padding:6px 20px">[جمع‌بندی یک‌خطی]</span></div></div>
<div class="paper" style="top:1020px;left:110px;right:110px;text-align:center;--r:-1.5deg;{an('drop',.8,.45)}"><div style="font-size:36px;font-weight:900;line-height:1.6">🧠 کوییز: [سؤال]</div><div style="font-size:34px;font-weight:800;margin-top:12px">🅰️ ... &nbsp; 🅱️ ... &nbsp; 🅲 ...</div></div>
<div class="c" style="top:1360px"><span class="strip y" style="font-size:46px;--r:-1deg;{an('slideIn',1.4)}">جواب درست فردا 👀</span></div>
{bob('light_bulb',150,1310,130,1.6,-6)}
''','T3 کارت + کوییز','📌 خلاصه')
T['T4_news']=page(f'''
<div class="c" style="top:350px"><span class="strip k" style="font-size:62px;--r:-1.5deg;{an('pop',0,.3)}">📰 [تیتر خبر در ۶ کلمه]</span></div>
<div class="paper" style="top:520px;left:80px;right:80px;--r:1deg;{an('drop',.1,.4)}"><div class="tape" style="top:-24px;right:100px;transform:rotate(5deg)"></div>
 <div style="font-size:36px;font-weight:700;line-height:1.9">🗳️ [چه اتفاقی افتاد]<br>🔍 [چرا مهمه]<br>📅 [از کِی / مرحله‌ی بعد]</div>
 <div style="margin-top:14px;font-size:26px;color:#666;font-weight:700">منبع: [نهاد] · [تاریخ]</div></div>
<div class="c" style="top:1030px"><span class="stamp" style="font-size:44px;border-color:#E08A00;color:#E08A00;animation:stampIn .4s 900ms both">⚠️ [مصوب / پیش‌نویس / پروژه]</span></div>
<div class="paper" style="top:1200px;left:110px;right:110px;text-align:center;--r:-1.5deg;{an('drop',1.3,.45)}"><div style="font-size:36px;font-weight:900">🗣️ نظرسنجی: [سؤال]</div><div style="font-size:34px;font-weight:800;margin-top:10px">🅰️ ... &nbsp; یا &nbsp; 🅱️ ...</div></div>
{e3('bar_chart',60,1130,150,1.6,8)}
''','T4 خبر','📰 خبر')
T['T5_occasion']=page(f'''
<div style="position:absolute;top:560px;left:0;right:0;text-align:center">
 <div style="font-size:44px;font-weight:700;color:#D4AF6A;animation:fin .6s 0ms both">[تاریخ مناسبت]</div>
 <div style="font-size:96px;font-weight:900;line-height:1.35;margin-top:18px;animation:fin .7s 150ms both">[عنوان مناسبت]</div>
 <div style="width:420px;height:3px;background:linear-gradient(90deg,transparent,#D4AF6A,transparent);margin:46px auto 0"></div>
 <div style="font-size:50px;font-weight:500;line-height:1.85;margin:46px 110px 0;color:#e9e3d6;animation:fin 1s 700ms both">[یک جمله‌ی قشنگ و اصیل]</div>
</div>''','T5 مناسبت','',theme='dark').replace("color:#777","color:#7d8796")
for k,h in T.items(): (D/f'{k}.html').write_text(h)
print(list(T))
