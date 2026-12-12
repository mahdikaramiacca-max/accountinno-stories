import pathlib, sys; sys.path.insert(0,'/home/claude/stories')
src=open('/home/claude/stories/kin/build.py').read(); exec(src[:src.index('S1=wrap')])
D=pathlib.Path('/home/claude/stories/abc')
CSS=CSS.replace('radial-gradient(circle at 50% 38%,#6b3f22 0%,#2a170d 55%,#120904 100%)','radial-gradient(circle at 50% 38%,#6a2a4e 0%,#2c0f22 55%,#12060d 100%)').replace('rgba(255,190,90,.35)','rgba(255,140,190,.30)').replace('#f3e3d3','#f6dbe8')
def wrap(body): return CSS+'<div class="bg"><div class="glow"></div><div class="sweep"></div></div><div class="cam">'+body+'</div><div style="position:absolute;top:262px;left:70px;color:rgba(255,255,255,.55);font-size:24px;font-weight:700">@accountinno · CMA · هزینه‌یابی</div><div style="position:absolute;top:262px;right:70px;background:#3b82f6;color:#fff;font-size:24px;font-weight:800;padding:2px 16px;border-radius:10px">آموزشی</div>'
L='color:#f6dbe8'
def card(x,emoji,title,val,cls,d,extra=''):
    return f'<div style="position:absolute;{x};width:430px;top:var(--top);border-radius:28px;background:rgba(255,255,255,.08);border:4px solid rgba(255,255,255,.3);padding:18px 10px 22px;text-align:center;color:#fff;{A1(d,.4) if d is not None else ''}{extra}"><img src="{A}{emoji}.png" style="width:120px"><div style="font-size:36px;font-weight:800">{title}</div>{val}</div>'
S1=wrap(f'''
<div class="t" style="top:330px;font-size:52px;{L}">یه قنادی، دو تا محصول</div>
<div style="--top:420px">{card('right:70px','bread','نون','<div style="font-size:30px">سود: <b style="font-size:72px">۲۰</b></div>','',None)}{card('left:70px','birthday_cake','کیک سفارشی','<div style="font-size:30px">سود: <b class="g" style="font-size:72px">۷۰</b> ⭐</div>','',None)}</div>
<div class="t" style="top:820px;font-size:56px"><span class="chip">حسابدار: «کیک ستاره‌ی ماست!»</span></div>
<div class="t" style="top:980px;font-size:58px;{A1(.8,.45)}">واقعاً؟ 🤨 کدوم سودده‌تره؟</div>
<div class="t" style="top:1110px;direction:rtl"><span class="opt" style="font-size:50px;{A1(1.2)}">نون</span><span class="opt" style="font-size:50px;{A1(1.45)}">کیک</span><span class="opt" style="font-size:50px;{A1(1.7)}">مساوی</span></div>
<div class="t" style="top:1330px;font-size:26px;color:rgba(255,255,255,.6)">ارقام به میلیون تومان · مثال فرضی</div>
<div class="t" style="top:1470px;font-size:30px;color:rgba(255,255,255,.75);{A1(2.2,.3)}">✅ جواب کوییز دیروز: ۱۵۰</div>
''')
S2=wrap(f'''
<div class="t" style="top:330px;font-size:54px;{L}">مسئله چیه؟ 🤔</div>
<div class="t" style="top:420px;font-size:44px;line-height:1.7">سربار ماهانه: <b class="y" style="font-size:60px">۱۰۰ میلیون</b><br><span style="font-size:34px;color:#f6dbe8">اجاره، برق، سفارش‌گیری، تنظیم فر…</span></div>
<div class="t" style="top:640px;font-size:42px;line-height:1.7;{A1(1.0,.4)}">حسابدار بر اساس <b>تعداد</b> تقسیمش کرده:<br>۹٬۰۰۰ نون 🍞 و ۱٬۰۰۰ کیک 🎂</div>
<div class="t" style="top:820px;font-size:56px;{A1(1.8,.45)}">نون <b class="r">۹۰</b> · کیک <b class="g">۱۰</b></div>
<div class="t" style="top:960px;font-size:42px;line-height:1.7;{A1(2.9,.4)}">ولی کیک‌ها سفارشی‌ان:<br><b class="y">۲۸۰ سفارش</b> در برابر ۲۰ سفارش نون</div>
<div class="t" style="top:1170px;font-size:54px;{A1(4.0,.45)}"><span class="chip">کی واقعاً سربار رو مصرف می‌کنه؟</span></div>
''')
rows=[('📋 سفارش‌گیری و تنظیم','۶۰','بر اساس تعداد سفارش','۴','۵۶',.3),('🔥 پخت','۴۰','بر اساس ساعت کار فر','۳۲','۸',1.1)]
R=''
for i,(a,amt,drv,b,c,d) in enumerate(rows):
    y=430+i*230
    R+=f'<div style="position:absolute;left:70px;right:70px;top:{y}px;border-radius:24px;background:rgba(255,255,255,.08);border:3px solid rgba(255,255,255,.28);padding:14px 26px;color:#fff;direction:rtl;{A1(d,.4)}"><div style="font-size:38px;font-weight:900">{a}: {amt}</div><div style="font-size:28px;color:#f6dbe8">{drv}</div><div style="font-size:36px;font-weight:800;margin-top:4px">🍞 نون: {b} · 🎂 کیک: <span class="y">{c}</span></div></div>'
S3=wrap(f'''
<div class="t" style="top:330px;font-size:50px;{L}">هزینه‌یابی بر مبنای فعالیت (ABC) 👇</div>
{R}
<div class="t" style="top:900px;font-size:42px;{A1(2.0,.4)}">سربار واقعی: نون <b>۳۶</b> · کیک <b class="r">۶۴</b></div>
<div style="position:absolute;left:70px;right:70px;top:1000px;display:flex;gap:30px;direction:rtl;{A1(2.6,.4)}">
 <div style="flex:1;text-align:center;color:#fff;border-radius:24px;background:rgba(60,224,138,.15);border:4px solid #3CE08A;padding:14px"><div style="font-size:34px;font-weight:800">🍞 سود نون</div><div style="font-size:100px;font-weight:900" class="g" ><span data-from="20" data-to="74" data-start="3100" data-dur="1100" data-dec="0"></span></div></div>
 <div style="flex:1;text-align:center;color:#fff;border-radius:24px;background:rgba(255,90,95,.15);border:4px solid #FF5A5F;padding:14px"><div style="font-size:34px;font-weight:800">🎂 سود کیک</div><div style="font-size:100px;font-weight:900" class="r"><span data-from="70" data-to="16" data-start="3100" data-dur="1100" data-dec="0"></span></div></div></div>
<div class="t" style="top:1300px;font-size:50px;{A1(4.5,.45)}"><span class="chip">ستاره‌ی واقعی، نون بود! 🍞</span></div>
<div class="t" style="top:1470px;font-size:24px;color:rgba(255,255,255,.55)">مثال فرضی · ارقام به میلیون تومان · سود قبل از سربار: نون ۱۱۰، کیک ۸۰</div>
''')
S4=wrap(f'''
<div class="t" style="top:330px;font-size:54px;{L}">نتیجه‌گیری 📌</div>
<div class="t y" style="top:420px;font-size:52px;line-height:1.4">سربار رو بر اساس کاری که هر محصول<br>واقعاً مصرف می‌کنه تقسیم کن</div>
<div class="t" style="top:600px;font-size:32px;color:#f6dbe8">محصولای کم‌تیراژ و پیچیده معمولاً از اونی که فکر می‌کنی گرون‌ترن</div>
<div style="position:absolute;left:80px;right:80px;top:720px;background:rgba(255,255,255,.1);border:4px solid rgba(255,255,255,.35);border-radius:30px;padding:24px 30px;text-align:center;color:#fff;{A1(1.0,.45)}">
 <div style="font-size:40px;font-weight:900">🧠 کوییز</div>
 <div style="font-size:34px;font-weight:800;line-height:1.75">هزینه‌ی تنظیم دستگاه: <b class="y">۵۰ میلیون</b><br>محصول الف: ۱۰ بار تنظیم · محصول ب: ۴۰ بار<br>سهم محصول ب چقدره؟</div>
 <div style="margin-top:14px;direction:rtl"><span class="opt" style="width:220px;font-size:48px;padding:12px 0 18px">۲۵</span><span class="opt" style="width:220px;font-size:48px;padding:12px 0 18px">۴۰</span><span class="opt" style="width:220px;font-size:48px;padding:12px 0 18px">۱۰</span></div>
 <div style="font-size:22px;color:rgba(255,255,255,.6);margin-top:6px">مثال فرضی · منبع مفهوم: IMA</div></div>
<div class="t" style="top:1470px;font-size:36px;color:rgba(255,255,255,.85);{A1(1.8,.4)}">جواب درست فردا 👀</div>
''')
import vrender
for i,h in [(1,S1)]:
    (D/f'a{i}.html').write_text(h); vrender.render(str(D/f'a{i}.html'),str(D/f'a{i}.mp4'),8)
print('ok')
