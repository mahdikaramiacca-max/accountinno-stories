import pathlib, sys; sys.path.insert(0,'/home/claude/stories')
D=pathlib.Path('/home/claude/stories/kin'); A='file:///home/claude/stories/assets3d/'
CSS='''<style>
.bg{position:absolute;inset:0;background:radial-gradient(circle at 50% 38%,#6b3f22 0%,#2a170d 55%,#120904 100%);overflow:hidden}
.glow{position:absolute;width:900px;height:900px;left:90px;top:300px;border-radius:50%;background:radial-gradient(circle,rgba(255,190,90,.35),transparent 65%);animation:breathe 4s ease-in-out infinite}
.sweep{position:absolute;top:-200px;bottom:-200px;width:260px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.08),transparent);transform:rotate(18deg);animation:sweep 3.2s linear infinite}
.cam{position:absolute;inset:0;animation:cam 8s linear both}
.t{position:absolute;left:0;right:0;text-align:center;color:#fff;font-weight:900}
.y{color:#FFD21F} .g{color:#3CE08A} .r{color:#FF5A5F}
.chip{display:inline-block;background:#FFD21F;color:#141414;padding:4px 34px 16px;border-radius:22px;transform:rotate(-2deg);box-shadow:0 20px 40px rgba(0,0,0,.4)}
.opt{display:inline-block;width:270px;margin:0 14px;padding:22px 0 30px;border-radius:28px;background:rgba(255,255,255,.1);border:4px solid rgba(255,255,255,.35);backdrop-filter:blur(6px);color:#fff;font-size:62px}
.minus{position:absolute;left:0;right:0;text-align:center;font-size:54px;font-weight:900;color:#FF8A8E}
.minus small{display:block;font-size:34px;color:#f3e3d3;font-weight:700}
@keyframes cam{from{transform:scale(1)}to{transform:scale(1.07)}}
@keyframes breathe{0%,100%{opacity:.7;transform:scale(1)}50%{opacity:1;transform:scale(1.08)}}
@keyframes sweep{from{left:-400px}to{left:1300px}}
@keyframes slam{0%{opacity:0;transform:scale(2.4)}60%{opacity:1;transform:scale(.92)}100%{opacity:1;transform:scale(1)}}
@keyframes shake{0%,100%{transform:translate(0,0)}20%{transform:translate(-14px,6px)}40%{transform:translate(12px,-8px)}60%{transform:translate(-8px,4px)}80%{transform:translate(6px,-2px)}}
@keyframes fly{0%{opacity:0;transform:translateY(40px) scale(.8)}15%{opacity:1;transform:none}75%{opacity:1;transform:none}100%{opacity:0;transform:translateY(-160px) scale(.9)}}
@keyframes flash{0%{opacity:0}30%{opacity:.85}100%{opacity:0}}
@keyframes on{from{opacity:0}to{opacity:1}}@keyframes off{from{opacity:1}to{opacity:0}}
@keyframes drain{0%,8.75%{transform:scaleY(1)}12.5%,24.4%{transform:scaleY(.686)}28%,40%{transform:scaleY(.226)}43.75%,55.6%{transform:scaleY(.156)}59.4%,100%{transform:scaleY(.08)}}
@keyframes floaty{0%,100%{transform:translateY(0) rotate(-4deg)}50%{transform:translateY(-22px) rotate(3deg)}}
</style>'''
def wrap(body): return CSS+'<div class="bg"><div class="glow"></div><div class="sweep"></div></div><div class="cam">'+body+'</div><div style="position:absolute;top:262px;left:70px;color:rgba(255,255,255,.55);font-size:24px;font-weight:700" class="ltr">@accountinno · پول برندها</div>'
A1=lambda d,dur=.45: f'animation:slam {dur}s {int(d*1000)}ms cubic-bezier(.2,.9,.25,1.05) both'
S1=wrap(f'''
<div class="t" style="top:330px;font-size:54px;color:#f3e3d3">یه قهوه‌ی</div>
<div class="t" style="top:390px;font-size:250px;line-height:1.1">۵ <span style="font-size:120px">دلاری</span></div>
<img src="{A}hot_beverage.png" style="position:absolute;left:380px;top:690px;width:320px;animation:floaty 3s ease-in-out infinite;filter:drop-shadow(0 30px 40px rgba(0,0,0,.6))">
<div class="t" style="top:1060px;font-size:66px"><span class="chip">استارباکس چقدرش رو سود می‌بره؟</span></div>
<div class="t" style="top:1250px;direction:rtl"><span class="opt" style="{A1(.6)}">۲ دلار</span><span class="opt" style="{A1(.9)}">۱ دلار</span><span class="opt" style="{A1(1.2)}">۴۰ سنت</span></div>
<div class="t" style="top:1470px;font-size:30px;color:rgba(255,255,255,.75);{A1(1.8,.3)}">✅ جواب کوییز دیروز: محیط کنترلی</div>
''')
steps=[('۱٫۵۷','قهوه، شیر، لیوان، حمل',5.00,3.43),('۲٫۳۰','شعبه: حقوق باریستا و اجاره',3.43,1.13),('۰٫۳۵','دفتر مرکزی',1.13,0.78),('۰٫۳۸','بقیه (استهلاک، بستن شعبه‌ها…)',0.78,0.40)]
chunks=''; cnt=''
for i,(v,lab,a,b) in enumerate(steps):
    t=.7+i*1.25
    chunks+=f'<div class="minus" style="top:1080px;opacity:0;animation:fly 1.25s {int(t*1000)}ms both">منهای {v} دلار<small>{lab}</small></div>'
cv=[(0,0.7,5.00,5.00)]+[(.7+i*1.25, .7+(i+1)*1.25 if i<3 else 9, a,b) for i,(v,lab,a,b) in enumerate(steps)]
counters=''
for j,(t0,t1,a,b) in enumerate(cv):
    counters+=f'<div class="t" style="top:470px;font-size:240px;direction:ltr;opacity:0;animation:on .01s {int(t0*1000)}ms both, off .01s {int(t1*1000)}ms forwards"><span>$</span><span data-from="{a}" data-to="{b}" data-start="{int(t0*1000)+150}" data-dur="500" data-dec="2"></span></div>'
S2=wrap(f'''
<div class="t" style="top:330px;font-size:54px;color:#f3e3d3">از هر ۵ دلار، چی می‌مونه؟</div>
{counters}
<div style="position:absolute;left:400px;top:1290px;width:280px;height:270px;border:8px solid rgba(255,255,255,.85);border-top:none;border-radius:0 0 46px 46px;overflow:hidden;box-shadow:0 30px 50px rgba(0,0,0,.5)"><div style="position:absolute;left:0;right:0;bottom:0;height:100%;background:linear-gradient(#a86a3d,#5a3218);transform-origin:bottom;animation:drain 8s linear both"></div></div>
<div style="position:absolute;left:690px;top:1330px;width:70px;height:150px;border:8px solid rgba(255,255,255,.85);border-left:none;border-radius:0 60px 60px 0"></div>
<div style="position:absolute;inset:0;background:#3CE08A;opacity:0;animation:flash .6s 5800ms both"></div>
{chunks}
<div class="t g" style="top:1050px;font-size:84px;{A1(5.9,.5)}">سود: فقط ۴۰ سنت 💰</div>
<div class="t" style="top:1170px;{A1(6.3,.4)}"><span style="display:inline-block;animation:shake .5s 6300ms both;font-size:44px;color:#fff">یعنی <span class="y">۷٫۹٪</span> فروش</span></div>
<div class="t" style="top:415px;font-size:24px;color:rgba(255,255,255,.6)">منبع: گزارش سالانه‌ی استارباکس، سال مالی ۲۰۲۵ · ۵ دلار مثال فرضیه، اعداد میانگین کل فروش</div>
''')
(D/'s1.html').write_text(S1); (D/'s2.html').write_text(S2)
import vrender
0 and vrender.render(str(D/'s1.html'),str(D/'s1.mp4'),8); 0 and vrender.render(str(D/'s2.html'),str(D/'s2.mp4'),8)
print('ok')
S3=wrap(f'''
<div class="t" style="top:330px;font-size:54px;color:#f3e3d3">ولی پارسال…</div>
<div class="t" style="top:430px;font-size:200px;line-height:1.1"><span style="position:relative;display:inline-block">۷۵ سنت<span style="position:absolute;left:-10px;top:52%;height:16px;background:#FF5A5F;border-radius:8px;animation:strike .4s 1200ms both"></span></span></div>
<div class="t g" style="top:700px;font-size:150px;{A1(1.7,.45)}">۴۰ سنت 📉</div>
<div class="t" style="top:960px;font-size:46px;{A1(2.6,.4)}">چرا نصف شد؟</div>
<div class="t" style="top:1080px;font-size:52px;{A1(3.2,.4)}"><span class="chip" style="background:#fff">👩‍🍳 باریستای بیشتر</span></div>
<div class="t" style="top:1230px;font-size:52px;{A1(3.9,.4)}"><span class="chip">🏚️ بستن کلی شعبه</span></div>
<div class="t" style="top:415px;font-size:24px;color:rgba(255,255,255,.6)">سود عملیاتی از هر ۵ دلار · گزارش سالانه‌ی استارباکس ۲۰۲۴ و ۲۰۲۵</div>
''')
S4=wrap(f'''
<div class="t" style="top:330px;font-size:54px;color:#f3e3d3">اسم این عدد چیه؟ 📌</div>
<div class="t y" style="top:430px;font-size:84px">حاشیه‌ی سود عملیاتی</div>
<div class="t" style="top:560px;font-size:44px;color:#f3e3d3">سود عملیاتی ÷ فروش</div>
<div class="t g" style="top:630px;font-size:200px;direction:ltr"><span data-from="0" data-to="7.9" data-start="300" data-dur="1400" data-dec="1"></span>%</div>
<div class="t" style="top:1000px;font-size:60px;{A1(1.8,.4)}"><span class="chip">کافه‌ی محله‌ی تو چی؟ 👇</span></div>
<div class="t" style="top:1470px;font-size:38px;color:rgba(255,255,255,.85);{A1(2.4,.4)}">فردا: یه برند معروف دیگه 👀</div>
''')
CSS2='<style>@keyframes strike{from{width:0}to{width:calc(100% + 20px)}}</style>'
(D/'s3.html').write_text(CSS2+S3); (D/'s4.html').write_text(S4)
0 and vrender.render(str(D/'s3.html'),str(D/'s3.mp4'),8); 0 and vrender.render(str(D/'s4.html'),str(D/'s4.mp4'),8)
print('ok34')
P=wrap(f'''
<div class="t" style="top:330px;font-size:54px;color:#f3e3d3">مسئله چیه؟ 🤔</div>
<div class="t" style="top:420px;font-size:44px;color:#f3e3d3">استارباکس سال ۲۰۲۵ فروخته:</div>
<div class="t" style="top:480px;font-size:190px;direction:ltr">$<span data-from="0" data-to="37.2" data-start="200" data-dur="1300" data-dec="1"></span><span style="font-size:80px"> B</span></div>
<div class="t" style="top:720px;font-size:46px;{A1(1.4,.4)}">یعنی <span class="y">۳۷٫۲ میلیارد دلار</span> 😳</div>
<div class="t" style="top:880px;font-size:58px;{A1(2.4,.45)}"><span class="chip">ولی فروش زیاد = سود زیاد؟</span></div>
<div class="t" style="top:1060px;font-size:40px;line-height:1.8;color:#f3e3d3;{A1(3.4,.4)}">هر فنجون که فروخته می‌شه،<br>اول باید <b class="r">هزینه‌ها</b> ازش کم بشه.<br>ببینیم از هر <b class="y">۵ دلار</b> چی می‌مونه 👇</div>
<div class="t" style="top:1500px;font-size:24px;color:rgba(255,255,255,.6)">منبع: گزارش سالانه‌ی استارباکس، سال مالی منتهی به ۲۸ سپتامبر ۲۰۲۵</div>
''')
Q=wrap(f'''
<div class="t" style="top:330px;font-size:54px;color:#f3e3d3">نتیجه‌گیری 📌</div>
<div class="t" style="top:420px;font-size:58px;line-height:1.5"><span class="y">فروش بالا ≠ سود بالا</span></div>
<div class="t" style="top:520px;font-size:38px;color:#f3e3d3;line-height:1.7">معیارش <b>حاشیه‌ی سود عملیاتی</b>ه:<br><span class="chip" style="background:#fff;font-size:40px">سود عملیاتی ÷ فروش</span></div>
<div class="t g" style="top:700px;font-size:44px">استارباکس: <b style="font-size:64px">۷٫۹٪</b></div>
<div style="position:absolute;left:80px;right:80px;top:830px;background:rgba(255,255,255,.1);border:4px solid rgba(255,255,255,.35);border-radius:30px;padding:26px 30px;text-align:center;color:#fff;{A1(1.2,.45)}">
 <div style="font-size:40px;font-weight:900">🧠 کوییز</div>
 <div style="font-size:36px;font-weight:800;line-height:1.7">یه کافه ماهی <b class="y">۱۰۰ میلیون</b> می‌فروشه<br>و <b class="r">۸۸ میلیون</b> هزینه‌ی عملیاتی داره.<br>حاشیه‌ی سود عملیاتیش چنده؟</div>
 <div style="font-size:24px;color:rgba(255,255,255,.6);margin-top:6px">مثال فرضی</div></div>
<div class="t" style="top:1470px;font-size:36px;color:rgba(255,255,255,.85);{A1(2.0,.4)}">جواب درست فردا 👀</div>
''')
(D/'p.html').write_text(P); (D/'q.html').write_text(Q)
vrender.render(str(D/'p.html'),str(D/'p.mp4'),8); vrender.render(str(D/'q.html'),str(D/'q.mp4'),8)
print('okPQ')
