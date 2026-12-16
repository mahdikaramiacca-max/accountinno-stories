import pathlib, sys; sys.path.insert(0,'/home/claude/stories')
src=open('/home/claude/stories/kin/build.py').read(); exec(src[:src.index('S1=wrap')])
D=pathlib.Path('/home/claude/stories/plec')
CSS=CSS.replace('radial-gradient(circle at 50% 38%,#6b3f22 0%,#2a170d 55%,#120904 100%)','radial-gradient(circle at 50% 38%,#5b2a8c 0%,#2a1046 55%,#12061f 100%)').replace('rgba(255,190,90,.35)','rgba(255,220,80,.25)').replace('#f3e3d3','#eadcff')
def wrap(body): return CSS+'<div class="bg"><div class="glow"></div><div class="sweep"></div></div><div class="cam">'+body+'</div><div style="position:absolute;top:262px;left:70px;color:rgba(255,255,255,.55);font-size:24px;font-weight:700">@accountinno · ترند 🔥</div><div style="position:absolute;top:262px;right:70px;background:#3b82f6;color:#fff;font-size:24px;font-weight:800;padding:2px 16px;border-radius:10px">آموزشی</div>'
L='color:#eadcff'
S1=wrap(f'''
<div class="t" style="top:340px;font-size:46px;{L}">اینترنت یه <b class="y">«نوع سوم عدد»</b> اختراع کرده 😂</div>
<div class="t" style="top:430px;font-size:330px;direction:ltr;line-height:1.1;font-family:V">|8</div>
<div class="t" style="top:820px;font-size:64px"><span class="chip">عدد پلکتیو!</span></div>
<div class="t" style="top:980px;font-size:46px;line-height:1.6;{A1(.8,.4)}">ولی ما حسابدارها<br>خیلی وقته عدد عجیب داریم 😎</div>
<div class="t" style="top:1470px;font-size:28px;color:rgba(255,255,255,.75);{A1(1.6,.3)}">✅ جواب کوییز قبلی: قانون بگه یا این یا مالیات بر درآمد</div>
''')
S2=wrap(f'''
<div class="t" style="top:330px;font-size:54px;{L}">ماجرا چیه؟ 🤔</div>
<div class="t" style="top:430px;font-size:42px;line-height:1.7;{A1(.2,.4)}">۳۰ نوامبر یه کاربر توی X نوشت:<br><span class="chip w" style="font-size:44px">«یه نوع سوم عدد ساختم»</span></div>
<div class="t" style="top:680px;font-size:44px;{A1(1.4,.4)}">یه خط صاف قبل از عدد 👇</div>
<div class="t y" style="top:740px;font-size:110px;direction:ltr;unicode-bidi:bidi-override;line-height:1.1;{A1(1.6,.4)}">|5</div>
<div class="t" style="top:880px;font-size:40px;{A1(2.2,.4)}">توی یه هفته حدود <b class="y">۶۸ هزار</b> لایک ❤️</div>
<div class="t" style="top:980px;font-size:44px;{A1(2.8,.4)}">قانونش چیه؟ <b class="r">هیچی!</b> 🤷</div>
<div class="t" style="top:1060px;font-size:40px;{A1(3.2,.4)}">حتی معلوم نیست دو تاش با هم جمع می‌شن یا نه!</div>
<div class="t" style="top:1180px;font-size:36px;color:#eadcff;{A1(4.0,.4)}">یه شوخیه که ریاضی‌دان‌ها هم سرش بحث کردن</div>
<div class="t" style="top:1480px;font-size:22px;color:rgba(255,255,255,.55)">منبع: MayhemCode، دسامبر ۲۰۲۶ · میم، نه ریاضی رسمی</div>
''')
S3=wrap(f'''
<div class="t" style="top:330px;font-size:52px;{L}">ولی حسابدارها چی؟ 😏</div>
<div class="t" style="top:420px;font-size:40px;line-height:1.6;{A1(.2,.4)}">از ۱۴۹۴ (کتاب لوکا پاچولی)<br>هر عدد ما <b class="y">«سمت»</b> داره: بدهکار یا بستانکار</div>
<div style="position:absolute;left:90px;right:90px;top:620px;display:flex;gap:28px;direction:rtl">
 <div style="flex:1;text-align:center;color:#fff;border-radius:24px;background:rgba(60,224,138,.15);border:4px solid #3CE08A;padding:18px;{A1(1.2,.4)}"><div style="font-size:30px;font-weight:800">۵۰۰ بدهکار<br>به «صندوق»</div><div style="font-size:70px">💰</div><div style="font-size:32px;font-weight:900" class="g">پول اومد</div></div>
 <div style="flex:1;text-align:center;color:#fff;border-radius:24px;background:rgba(255,90,95,.15);border:4px solid #FF5A5F;padding:18px;{A1(1.8,.4)}"><div style="font-size:30px;font-weight:800">۵۰۰ بدهکار<br>به «هزینه»</div><div style="font-size:70px">💸</div><div style="font-size:32px;font-weight:900" class="r">پول رفت</div></div></div>
<div class="t" style="top:1000px;font-size:42px;{A1(2.8,.4)}">یه عدد، دو تا معنی 🤯</div>
<div class="t" style="top:1100px;font-size:40px;line-height:1.6;{A1(3.6,.4)}">ولی قانونش محکمه ⚖️</div>
<div class="t" style="top:1180px;font-size:46px;direction:rtl;{A1(4.2,.4)}"><span class="chip">جمع بدهکار = جمع بستانکار</span></div>
<div class="t" style="top:1320px;font-size:80px;direction:ltr;{A1(4.8,.4)}"><span class="g"><span data-from="0" data-to="500" data-start="5000" data-dur="800"></span> = <span data-from="0" data-to="500" data-start="5000" data-dur="800"></span> ✓</span></div>
''')
S4=wrap(f'''
<div class="t" style="top:330px;font-size:54px;{L}">نتیجه‌گیری 📌</div>
<div class="t y" style="top:420px;font-size:54px;line-height:1.4">فرق ما با عدد پلکتیو؟<br>عددهای ما قانون دارن 😎</div>
<div style="position:absolute;left:80px;right:80px;top:640px;background:rgba(255,255,255,.1);border:4px solid rgba(255,255,255,.35);border-radius:30px;padding:24px 30px;text-align:center;color:#fff;{A1(1.0,.45)}">
 <div style="font-size:40px;font-weight:900">🧠 کوییز</div>
 <div style="font-size:38px;font-weight:800;line-height:1.7">توی صورت‌های مالی<br>عدد <b class="y ltr">(500)</b> یعنی چی؟</div>
 <div style="margin-top:10px">''' + ''.join(f'<div style="margin:14px auto;width:700px;padding:14px 0 22px;border-radius:24px;background:rgba(255,255,255,.1);border:4px solid rgba(255,255,255,.35);font-size:46px;font-weight:900">{t}</div>' for t in ['۵۰۰ مثبت','منفی ۵۰۰','حدوداً ۵۰۰']) + f'''</div></div>
<div class="t" style="top:1350px;font-size:34px;color:#eadcff;{A1(1.6,.4)}">بفرست برای اون رفیقت که ریاضی‌دوسته 😄</div>
<div class="t" style="top:1470px;font-size:36px;color:rgba(255,255,255,.85);{A1(2.0,.4)}">جواب درست فردا 👀</div>
''')
import vrender
for i,h in [(2,S2)]:
    (D/f'p{i}.html').write_text(h); vrender.render(str(D/f'p{i}.html'),str(D/f'p{i}.mp4'),8)
print('ok')
