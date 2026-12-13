import pathlib, sys; sys.path.insert(0,'/home/claude/stories')
src=open('/home/claude/stories/kin/build.py').read(); exec(src[:src.index('S1=wrap')])
D=pathlib.Path('/home/claude/stories/ey')
CSS=CSS.replace('radial-gradient(circle at 50% 38%,#6b3f22 0%,#2a170d 55%,#120904 100%)','radial-gradient(circle at 50% 38%,#2b2f6b 0%,#12143a 55%,#07081a 100%)').replace('rgba(255,190,90,.35)','rgba(255,90,110,.25)').replace('#f3e3d3','#dde0ff')
def wrap(body): return CSS+'<div class="bg"><div class="glow"></div><div class="sweep"></div></div><div class="cam">'+body+'</div><div style="position:absolute;top:262px;left:70px;color:rgba(255,255,255,.55);font-size:24px;font-weight:700">@accountinno · حدس بزن 🎯</div><div style="position:absolute;top:262px;right:70px;background:#E08A00;color:#fff;font-size:24px;font-weight:800;padding:2px 16px;border-radius:10px">خبر</div>'
L='color:#dde0ff'
def opt(t,d,anim=True): return f'<div style="margin:16px auto;width:760px;padding:18px 0 26px;border-radius:26px;background:rgba(255,255,255,.1);border:4px solid rgba(255,255,255,.35);color:#fff;font-size:50px;font-weight:900;{A1(d,.4) if anim else ""}">{t}</div>'
S1=wrap(f'''
<div class="t" style="top:340px;font-size:42px;{L}">رکورد جریمه‌ی کمیسیون بورس آمریکا</div>
<div class="t" style="top:405px;font-size:42px;{L}">برای یه مؤسسه‌ی حسابرسی (۲۰۲۲) 👇</div>
<div class="t r" style="top:470px;font-size:200px;direction:ltr;line-height:1.1">$100M</div>
<div class="t" style="top:720px;font-size:62px"><span class="chip">برای چی بود؟ 🤔</span></div>
<div style="position:absolute;left:0;right:0;top:880px;text-align:center">{opt('🅰️ امضای صورت مالی جعلی',.6)}{opt('🅱️ تقلب توی امتحان اخلاق',.85)}{opt('🅲 پول‌شویی',1.1)}</div>
<div class="t" style="top:1470px;font-size:30px;color:rgba(255,255,255,.75);{A1(1.6,.3)}">✅ جواب کوییز دیروز: ۴۰</div>
''')
S2=wrap(f'''
<div class="t" style="top:330px;font-size:54px;{L}">جواب: 🅱️</div>
<div class="t" style="top:420px;font-size:90px;{A1(.2,.45)}">تقلب توی <span class="y">امتحان اخلاق!</span></div>
<img src="{A}face_with_hand_over_mouth.png" style="position:absolute;left:400px;top:560px;width:280px;animation:floaty 3s ease-in-out infinite;{A1(.6,.4)}">
<div class="t" style="top:860px;font-size:48px;line-height:1.7;{A1(1.4,.4)}">ارنست اند یانگ (EY) · ۲۰۲۲<br>نزدیک <b class="y">۵۰ حسابرس</b> جواب‌های بخش اخلاق<br>امتحان CPA رو بین خودشون پخش کردن</div>
<div class="t" style="top:1170px;font-size:40px;color:#dde0ff;{A1(2.8,.4)}">از ۲۰۱۷ تا ۲۰۲۱ · صدها نفر هم توی دوره‌های آموزشی</div>
<div class="t r" style="top:1260px;font-size:120px;direction:ltr;{A1(3.4,.45)}">$<span data-from="0" data-to="100" data-start="3600" data-dur="1100"></span>M</div>
<div class="t" style="top:1470px;font-size:24px;color:rgba(255,255,255,.55)">منبع: کمیسیون بورس آمریکا (SEC)، ۲۸ ژوئن ۲۰۲۲</div>
''')
S3=wrap(f'''
<div class="t" style="top:330px;font-size:60px;{A1(0,.4)}">بدتر از تقلب؟ 🙈</div>
<div class="t" style="top:450px;font-size:46px;line-height:1.7;{A1(.6,.4)}">به کمیسیون گفتن:<br><span class="chip" style="font-size:54px">«ما مشکل تقلب نداریم»</span></div>
<div class="t" style="top:700px;font-size:44px;line-height:1.7;{A1(2.0,.4)}">ولی تحقیق داخلی خودشون<br>تقلب رو <b class="r">پیدا کرده بود</b> و گزارشش نکردن</div>
<div class="t" style="top:920px;font-size:38px;line-height:1.6;{A1(3.4,.4)}">تنها هم نبودن: KPMG هم سال ۲۰۱۹<br><b class="y">۵۰ میلیون دلار</b> برای تقلب توی آزمون‌های داخلی</div>
<div style="position:absolute;left:90px;right:90px;top:1110px;border:4px solid rgba(255,255,255,.3);background:rgba(255,255,255,.08);border-radius:26px;padding:20px;text-align:center;color:#fff;{A1(4.6,.4)}"><div style="font-size:30px;font-weight:800;color:#a9b0ff">موضع EY:</div><div style="font-size:36px;font-weight:800;line-height:1.6">پخش کردن جواب، خلاف کد رفتاری ماست؛<br>به توافق با کمیسیون عمل می‌کنیم</div></div>
''')
S4=wrap(f'''
<div class="t" style="top:330px;font-size:54px;{L}">نتیجه‌گیری 📌</div>
<div class="t y" style="top:420px;font-size:58px;line-height:1.4">سرمایه‌ی اصلی حسابرس، اعتماده</div>
<div class="t" style="top:520px;font-size:36px;line-height:1.6;color:#dde0ff">کسی که توی امتحان اخلاق تقلب کنه،<br>امضاش زیر صورت مالی چقدر می‌ارزه؟</div>
<div style="position:absolute;left:80px;right:80px;top:700px;background:rgba(255,255,255,.1);border:4px solid rgba(255,255,255,.35);border-radius:30px;padding:24px 30px;text-align:center;color:#fff;{A1(1.0,.45)}">
 <div style="font-size:40px;font-weight:900">🧠 کوییز</div>
 <div style="font-size:36px;font-weight:800;line-height:1.7">کدوم اصل آیین رفتار حرفه‌ای<br>اینجا زیر پا گذاشته شد؟</div>
 <div style="margin-top:12px">{opt('درستکاری',0,False)}{opt('رازداری',0,False)}{opt('صلاحیت حرفه‌ای',0,False)}</div>
 <div style="font-size:22px;color:rgba(255,255,255,.6);margin-top:4px">بر اساس آیین رفتار حرفه‌ای IESBA</div></div>
<div class="t" style="top:1470px;font-size:36px;color:rgba(255,255,255,.85);{A1(1.8,.4)}">جواب درست فردا 👀</div>
''')
import vrender
for i,h in [(1,S1),(3,S3)]:
    (D/f'e{i}.html').write_text(h); vrender.render(str(D/f'e{i}.html'),str(D/f'e{i}.mp4'),8)
print('ok')
