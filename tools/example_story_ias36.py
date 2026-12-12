import pathlib, sys; sys.path.insert(0,'/home/claude/stories')
src=open('/home/claude/stories/kin/build.py').read(); exec(src[:src.index('S1=wrap')])
D=pathlib.Path('/home/claude/stories/ias36')
CSS=CSS.replace('radial-gradient(circle at 50% 38%,#6b3f22 0%,#2a170d 55%,#120904 100%)','radial-gradient(circle at 50% 38%,#24476b 0%,#0f2034 55%,#060c15 100%)').replace('rgba(255,190,90,.35)','rgba(90,190,255,.30)').replace('#f3e3d3','#cfe3f5')
CSS+='<style>.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(120,180,240,.07) 2px,transparent 2px),linear-gradient(90deg,rgba(120,180,240,.07) 2px,transparent 2px);background-size:90px 90px}@keyframes strike{from{width:0}to{width:calc(100% + 20px)}}</style>'
def wrap(body,tag='IFRS · IAS 36'): return CSS+'<div class="bg"><div class="grid"></div><div class="glow"></div><div class="sweep"></div></div><div class="cam">'+body+f'</div><div style="position:absolute;top:262px;left:70px;color:rgba(255,255,255,.55);font-size:24px;font-weight:700">@accountinno · {tag}</div><div style="position:absolute;top:262px;right:70px;background:#1E9E62;color:#fff;font-size:24px;font-weight:800;padding:2px 16px;border-radius:10px">مصوب</div>'
L='color:#cfe3f5'
S1=wrap(f'''
<div class="t" style="top:330px;font-size:52px;{L}">توی دفاتر نوشته:</div>
<div class="t" style="top:390px;font-size:210px;line-height:1.1">۶۰۰ <span style="font-size:90px">میلیون</span></div>
<img src="{A}printer.png" style="position:absolute;left:390px;top:640px;width:300px;animation:floaty 3s ease-in-out infinite;filter:drop-shadow(0 30px 40px rgba(0,0,0,.6))">
<div class="t" style="top:980px;font-size:62px"><span class="chip">ولی بازار می‌گه ۲۵۰ 😬</span></div>
<div class="t" style="top:1130px;font-size:56px;{A1(.7,.45)}">کدومش درسته؟</div>
<div class="t" style="top:1260px;direction:rtl"><span class="opt" style="font-size:52px;{A1(1.1)}">۶۰۰</span><span class="opt" style="font-size:52px;{A1(1.35)}">۲۵۰</span><span class="opt" style="font-size:52px;{A1(1.6)}">هیچ‌کدوم</span></div>
<div class="t" style="top:1470px;font-size:30px;color:rgba(255,255,255,.75);{A1(2.1,.3)}">✅ جواب کوییز دیروز: ۱۲٪</div>
''')
S2=wrap(f'''
<div class="t" style="top:330px;font-size:54px;{L}">مسئله چیه؟ 🤔</div>
<div class="t" style="top:430px;font-size:46px;line-height:1.75">یه چاپخونه دستگاهی داره که<br>بعد از استهلاک <b class="y">۶۰۰ میلیون</b> توی دفاترشه.</div>
<div class="t" style="top:640px;font-size:46px;line-height:1.75;{A1(1.0,.4)}">ولی دستگاه‌های جدید اومدن 🆕<br>و مشتری‌ها کمتر شدن 📉</div>
<div class="t" style="top:860px;font-size:60px;{A1(2.0,.45)}"><span class="chip">توی ترازنامه همون ۶۰۰ بمونه؟</span></div>
<div style="position:absolute;left:90px;right:90px;top:1040px;border:4px solid rgba(255,255,255,.35);background:rgba(255,255,255,.08);border-radius:28px;padding:24px;text-align:center;color:#fff;{A1(3.2,.4)}">
<div style="font-size:34px;font-weight:800;color:#9fd0ff">قاعده‌ی IAS 36:</div>
<div style="font-size:44px;font-weight:900;line-height:1.6">دارایی نباید بیشتر از<br><span class="y">مبلغ بازیافتنی</span>‌ش نشون داده بشه</div></div>
''')
S3=wrap(f'''
<div class="t" style="top:330px;font-size:52px;{L}">مبلغ بازیافتنی = بیشترِ این دو تا 👇</div>
<div style="position:absolute;left:70px;width:440px;top:450px;border-radius:28px;background:rgba(255,255,255,.08);border:4px solid rgba(255,255,255,.3);padding:24px 10px;text-align:center;color:#fff;{A1(.3,.4)}">
 <div style="font-size:32px;font-weight:800;line-height:1.5">ارزش منصفانه<br>منهای مخارج فروش</div><div style="font-size:24px;color:#cfe3f5">(اگه الان بفروشیمش)</div>
 <div style="font-size:100px;font-weight:900">۲۵۰</div></div>
<div style="position:absolute;right:70px;width:440px;top:450px;border-radius:28px;background:rgba(60,224,138,.15);border:5px solid #3CE08A;padding:24px 10px;text-align:center;color:#fff;{A1(.9,.4)}">
 <div style="font-size:32px;font-weight:800;line-height:1.5">ارزش اقتصادی<br>(ارزش در استفاده)</div><div style="font-size:24px;color:#cfe3f5">(ارزش فعلی پولی که هنوز درمیاره)</div>
 <div style="font-size:100px;font-weight:900" class="g">۴۰۰ ✓</div></div>
<div class="t" style="top:870px;font-size:44px;{A1(1.8,.4)}">مبلغ بازیافتنی: <b class="g" style="font-size:60px">۴۰۰</b></div>
<div class="t" style="top:980px;font-size:150px;direction:ltr;{A1(2.5,.4)}"><span data-from="600" data-to="400" data-start="2900" data-dur="900" data-dec="0"></span></div>
<div style="position:absolute;inset:0;background:#FF5A5F;opacity:0;animation:flash .6s 3900ms both"></div>
<div class="t r" style="top:1200px;font-size:62px;{A1(4.0,.45)}">زیان کاهش ارزش: ۲۰۰ میلیون</div>
<div class="t" style="top:1310px;font-size:36px;color:#cfe3f5;{A1(4.6,.4)}">میره توی صورت سود و زیان 📉</div>
<div class="t" style="top:1480px;font-size:24px;color:rgba(255,255,255,.55)">اعداد چاپخونه: مثال فرضی · منبع قاعده: IAS 36، بنیاد IFRS</div>
''')
S4=wrap(f'''
<div class="t" style="top:330px;font-size:54px;{L}">نتیجه‌گیری 📌</div>
<div class="t y" style="top:420px;font-size:58px">دفاتر نباید از واقعیت گرون‌تر باشن</div>
<div class="t" style="top:530px;font-size:34px;line-height:1.7;color:#fff"><span class="chip" style="background:#fff;font-size:34px">زیان کاهش ارزش = مبلغ دفتری − مبلغ بازیافتنی</span></div>
<div class="t" style="top:640px;font-size:28px;line-height:1.5;color:#cfe3f5">مبلغ بازیافتنی = بیشترِ «ارزش منصفانه منهای مخارج فروش»<br>و «ارزش اقتصادی»</div>
<div style="position:absolute;left:80px;right:80px;top:780px;background:rgba(255,255,255,.1);border:4px solid rgba(255,255,255,.35);border-radius:30px;padding:24px 30px;text-align:center;color:#fff;{A1(1.0,.45)}">
 <div style="font-size:40px;font-weight:900">🧠 کوییز</div>
 <div style="font-size:34px;font-weight:800;line-height:1.75">مبلغ دفتری: <b class="y">۵۰۰</b><br>ارزش منصفانه منهای مخارج فروش: <b>۳۵۰</b><br>ارزش اقتصادی: <b>۳۰۰</b><br>زیان کاهش ارزش چنده؟</div>
 <div style="margin-top:14px;direction:rtl"><span class="opt" style="width:220px;font-size:48px;padding:12px 0 18px">۲۰۰</span><span class="opt" style="width:220px;font-size:48px;padding:12px 0 18px">۱۵۰</span><span class="opt" style="width:220px;font-size:48px;padding:12px 0 18px">۵۰</span></div>
 <div style="font-size:22px;color:rgba(255,255,255,.6);margin-top:6px">مثال فرضی · اعداد به میلیون تومان</div></div>
<div class="t" style="top:1470px;font-size:36px;color:rgba(255,255,255,.85);{A1(1.8,.4)}">جواب درست فردا 👀</div>
''')
import vrender
for i,h in [(4,S4)]:
    (D/f'i{i}.html').write_text(h); vrender.render(str(D/f'i{i}.html'),str(D/f'i{i}.mp4'),8)
print('ok')
