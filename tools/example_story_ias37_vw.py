import pathlib, sys; sys.path.insert(0,'/home/claude/stories')
src=open('/home/claude/stories/kin/build.py').read(); exec(src[:src.index('S1=wrap')])
D=pathlib.Path('/home/claude/stories/vw')
CSS=CSS.replace('radial-gradient(circle at 50% 38%,#6b3f22 0%,#2a170d 55%,#120904 100%)','radial-gradient(circle at 50% 38%,#3d3f46 0%,#1a1b1f 55%,#0a0a0c 100%)').replace('rgba(255,190,90,.35)','rgba(255,150,60,.28)').replace('#f3e3d3','#e6e6ea')
def wrap(body): return CSS+'<div class="bg"><div class="glow"></div><div class="sweep"></div></div><div class="cam">'+body+'</div><div style="position:absolute;top:262px;left:70px;color:rgba(255,255,255,.55);font-size:24px;font-weight:700">@accountinno · IFRS · IAS 37</div><div style="position:absolute;top:262px;right:70px;background:#1E9E62;color:#fff;font-size:24px;font-weight:800;padding:2px 16px;border-radius:10px">مصوب</div>'
L='color:#e6e6ea'
def row(icon,txt,d,ok=True): return f'<div style="display:flex;align-items:center;gap:20px;direction:rtl;margin:14px 0;{A1(d,.4)}"><img src="{A}{"check_mark_button" if ok else "cross_mark"}.png" style="width:70px"><div style="font-size:38px;font-weight:800;color:#fff;text-align:right">{txt}</div></div>'
S1=wrap(f'''
<div class="t" style="top:330px;font-size:48px;{L}">فولکس‌واگن، ۲۰۱۵ 🚗💨</div>
<div class="t" style="top:410px;font-size:44px;{L}">قبل از اینکه حتی یه یورو جریمه بده…</div>
<div class="t" style="top:480px;font-size:180px;direction:ltr;line-height:1.1;color:#ff9a3c">€6.7B</div>
<div class="t" style="top:700px;font-size:50px">هزینه ثبت کرد 😳</div>
<img src="{A}automobile.png" style="position:absolute;left:400px;top:800px;width:280px;animation:floaty 3s ease-in-out infinite">
<div class="t" style="top:1110px;font-size:64px"><span class="chip">چرا؟ 🤔</span></div>
<div class="t" style="top:1470px;font-size:30px;color:rgba(255,255,255,.75);{A1(1.2,.3)}">✅ جواب کوییز دیروز: درستکاری</div>
''')
S2=wrap(f'''
<div class="t" style="top:330px;font-size:54px;{L}">ماجرا چی بود؟</div>
<div class="t" style="top:430px;font-size:46px;line-height:1.75;{A1(.3,.4)}">۱۸ سپتامبر ۲۰۱۵ لو رفت که<br>یه نرم‌افزار، موقع <b class="y">تست آلایندگی</b><br>دود ماشین‌ها رو کم نشون می‌داده</div>
<div class="t" style="top:760px;font-size:60px;{A1(1.8,.45)}"><b style="color:#ff9a3c;font-size:110px">۱۱ میلیون</b><br>خودرو 🚗</div>
<div class="t" style="top:1060px;font-size:52px;line-height:1.5;{A1(3.4,.45)}"><span class="chip">هزینه‌ای که هنوز نپرداخته رو<br>الان ثبت کنیم؟</span></div>
''')
S3=wrap(f'''
<div class="t" style="top:330px;font-size:50px;{L}">IAS 37 می‌گه ذخیره ثبت کن، اگه:</div>
<div style="position:absolute;left:110px;right:110px;top:430px">
{row('','۱. تعهد فعلی داری (باید ماشین‌ها رو درست کنی)',.3)}{row('','۲. خروج پول محتمله',.9)}{row('','۳. می‌تونی مبلغ رو قابل اتکا برآورد کنی',1.5)}</div>
<div class="t" style="top:810px;font-size:44px;{A1(2.2,.4)}">ذخیره‌ی فراخوان: <b style="color:#ff9a3c;font-size:64px">۶٫۷ میلیارد یورو</b></div>
<div class="t" style="top:920px;font-size:38px;{A1(2.8,.4)}">نتیجه‌ی عملیاتی فصل سوم:</div>
<div class="t" style="top:980px;font-size:130px;direction:ltr;{A1(3.0,.4)}"><span class="r">€<span data-from="3.23" data-to="-3.48" data-start="3200" data-dur="1200" data-dec="2"></span>B</span></div>
<div class="t" style="top:1170px;font-size:40px;{A1(4.4,.4)}"><span class="chip w">اولین زیان فصلی در ۱۵ سال</span></div>
<div style="position:absolute;left:90px;right:90px;top:1280px;border:3px solid rgba(255,255,255,.3);background:rgba(255,255,255,.07);border-radius:22px;padding:14px 20px;text-align:center;color:#fff;{A1(5.2,.4)}"><div style="font-size:32px;font-weight:800">ولی جریمه‌ها و دعاوی حقوقی؟ ❌ شرط ۳</div><div style="font-size:27px;color:#ddd">خود شرکت گفت فعلاً برآوردشون «غیرممکنه» ← فقط افشا (بدهی احتمالی)</div></div>
<div class="t" style="top:1480px;font-size:22px;color:rgba(255,255,255,.55)">منبع: گزارش فصل سوم ۲۰۱۵ فولکس‌واگن، Reuters · سود عملیاتی فصل سوم ۲۰۱۴: ۳٫۲۳ میلیارد</div>
''')
S4=wrap(f'''
<div class="t" style="top:330px;font-size:54px;{L}">نتیجه‌گیری 📌</div>
<div class="t y" style="top:420px;font-size:52px;line-height:1.4">هزینه‌ی آینده هم می‌تونه<br>همین امروز سود رو ببره</div>
<div class="t" style="top:580px;font-size:34px;line-height:1.6;color:#e6e6ea">هر سه شرط ✓ ← <b>ذخیره</b> · یکی‌شون ✗ ← <b>افشا</b></div>
<div style="position:absolute;left:80px;right:80px;top:690px;background:rgba(255,255,255,.1);border:4px solid rgba(255,255,255,.35);border-radius:30px;padding:24px 30px;text-align:center;color:#fff;{A1(1.0,.45)}">
 <div style="font-size:40px;font-weight:900">🧠 کوییز</div>
 <div style="font-size:35px;font-weight:800;line-height:1.7">مشتری شکایت کرده.<br>وکیل می‌گه احتمال باختن <b class="y">۳۰٪</b>ه.<br>حسابدار چی کار کنه؟</div>
 <div style="margin-top:10px">''' + ''.join(f'<div style="margin:14px auto;width:700px;padding:14px 0 22px;border-radius:24px;background:rgba(255,255,255,.1);border:4px solid rgba(255,255,255,.35);font-size:46px;font-weight:900">{t}</div>' for t in ['ذخیره ثبت کنه','فقط افشا کنه','هیچ کاری نکنه']) + f'''</div>
 <div style="font-size:22px;color:rgba(255,255,255,.6);margin-top:4px">مثال فرضی</div></div>
<div class="t" style="top:1480px;font-size:36px;color:rgba(255,255,255,.85);{A1(1.8,.4)}">جواب درست فردا 👀</div>
''')
import vrender
for i,h in enumerate([S1,S2,S3,S4],1):
    (D/f'v{i}.html').write_text(h); vrender.render(str(D/f'v{i}.html'),str(D/f'v{i}.mp4'),8)
print('ok')
