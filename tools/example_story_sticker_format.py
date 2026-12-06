import pathlib
src=pathlib.Path('/home/claude/stories/issb/build2.py').read_text()
exec(src[:src.index('S={}')].replace("D=pathlib.Path(__file__).parent","D=pathlib.Path('/home/claude/stories/crypto')"))
N=3
def prog(k,c): return '<div class="prog">'+''.join(f'<i style="{"background:"+c if i<=k else "background:rgba(0,0,0,.12)"}"></i>' for i in range(1,N+1))+'</div>'
C+="""<style>
@keyframes slam{0%{opacity:0;transform:scale(1.8)}70%{opacity:1;transform:scale(.95)}100%{opacity:1;transform:scale(1)}}
.rc{background:#fff;border-radius:18px;padding:24px 32px;box-shadow:0 18px 50px rgba(0,0,0,.12);font-size:38px;font-weight:700}
.rc .row{display:flex;justify-content:space-between;padding:12px 0;border-bottom:3px dashed #e3e3e3}
.lab{display:inline-block;font-size:26px;font-weight:700;padding:6px 18px;border-radius:30px}
</style>"""
fa=lambda n: str(n).translate(str.maketrans("0123456789","۰۱۲۳۴۵۶۷۸۹"))
FOOTC=FOOT.replace('<span class="ltr">ISSB</span>','<span class="ltr">IASB · Crypto</span>')
S={}
S[1]=(8,f"""<body style="background:#EEF9F1;color:#0f2a14">{C}<div class="badge a" style="animation:pop .4s 100ms both;color:#2E7D4F;background:rgba(46,158,79,.12)">✅ جواب کوییز دیروز</div>{prog(1,'#2E9E4F')}
<div class="pad" style="top:330px;text-align:center">
  <div class="a" style="font-size:240px;line-height:1;animation:slam .4s 0ms both">🍇</div>
  <div class="a h" style="font-size:90px;margin-top:10px;animation:up .35s 200ms both">منفی {fa(25)} روز</div>
  <div class="rc a" style="margin-top:34px;animation:up .4s 900ms both">
    <div class="row"><span>📦 قفسه</span><span>{fa(15)}</span></div>
    <div class="row"><span>🧾 + مشتری (نقد)</span><span>{fa(0)}</span></div>
    <div class="row"><span>🤝 − پخش‌کننده</span><span>({fa(40)})</span></div>
    <div class="row" style="border:0;color:#2E9E4F;font-weight:900"><span>= CCC</span><span style="unicode-bidi:bidi-override;direction:ltr">−{fa(25)}</span></div>
  </div>
  <div class="a" style="font-size:40px;font-weight:800;line-height:1.6;margin-top:34px;animation:up .4s 2200ms both">سوپرمارکت پول مشتری رو <b>۲۵ روز زودتر</b><br>از اینکه به پخش‌کننده بده، گرفته 😎</div>
  <div class="a" style="display:inline-block;background:#FFD23F;color:#2b2200;border-radius:18px;padding:14px 26px;margin-top:30px;font-size:36px;font-weight:800;transform:rotate(-1.5deg);animation:pop .4s 3600ms both">اگه 🍇 رو زدی، یه مدیرمالی بالقوه‌ای 👏</div>
</div>
{FOOT.replace('<span class="ltr">ISSB</span>','<span class="ltr">CCC · CMA</span>')}</body>""")
S[2]=(8,f"""<body style="background:#16130A;color:#fff">{C}<div class="badge a" style="animation:pop .4s 100ms both;color:#F7B731;background:rgba(247,183,49,.14)">📘 آموزشی · رویه‌ی فعلی</div>{prog(2,'#F7B731')}
<div class="pad" style="top:330px;text-align:center">
  <div class="a h" style="font-size:66px;line-height:1.4;animation:up .3s 0ms both">شرکتت بیت‌کوین داره ₿<br>قیمتش <span style="color:#3DDC84">۲ برابر</span> شده 📈</div>
  <div class="a" style="font-size:50px;font-weight:800;margin-top:40px;color:#ddd;animation:up .35s 700ms both">توی ترازنامه با چه عددی میاد؟</div>
  <div class="a" style="margin-top:46px;animation:slam .45s 2000ms both"><span style="display:inline-block;background:#F7B731;color:#16130A;border-radius:22px;padding:18px 34px;font-size:64px;font-weight:900">اغلب: بهای تمام‌شده 🤯</span></div>
  <div class="a" style="font-size:36px;font-weight:700;line-height:1.7;margin-top:40px;color:#ccc;animation:up .4s 3000ms both">طبق تصمیم کمیته‌ی تفسیر <span class="ltr">IFRS</span> (<span class="ltr">2019</span>)<br>کریپتو معمولاً «دارایی نامشهود» حساب می‌شه <span class="ltr">(IAS 38)</span></div>
  <div class="a" style="font-size:30px;font-weight:600;line-height:1.6;margin-top:26px;color:#999;animation:up .4s 4200ms both">مگر اینکه کارت خرید و فروشش باشه <span class="ltr">(IAS 2)</span></div>
</div>
{FOOTC.replace('color:#555','color:#888')}</body>""")
S[3]=(8,f"""<body style="background:#F3F6FB;color:#13223a">{C}<div class="badge a" style="animation:pop .4s 100ms both;color:#C0392B;background:rgba(215,38,61,.10)">📰 خبر · <span class="ltr">IASB</span> نوامبر <span class="ltr">2026</span></div>{prog(3,'#1C8FC4')}
<div class="pad" style="top:370px;text-align:center">
  <div class="a h" style="font-size:58px;line-height:1.45;animation:up .3s 0ms both">ولی ممکنه عوض بشه 👀</div>
  <div class="rc a" style="margin-top:30px;text-align:right;font-size:36px;line-height:1.7;animation:up .4s 400ms both">
    <div>🗳️ <span class="ltr">IASB</span> یه پروژه‌ی محدود برای حسابداری کریپتو و استیبل‌کوین اضافه کرد <span style="color:#667">({fa(12)} از {fa(13)} عضو موافق)</span></div>
    <div style="margin-top:14px">🔍 بررسی: اندازه‌گیری به <b>ارزش منصفانه</b> از طریق سود و زیان</div>
    <div style="margin-top:14px">🪙 و اینکه بعضی استیبل‌کوین‌ها <b>معادل نقد</b> حساب بشن یا نه</div>
  </div>
  <div class="a" style="margin-top:22px;animation:pop .4s 1800ms both"><span class="lab" style="background:#FFF3D6;color:#9a6a00">⚠️ تازه شروع شده؛ هنوز پیش‌نویس یا استاندارد نیست</span></div>
  <div style="height:380px"></div>
  <div class="a" style="font-size:34px;font-weight:800;color:#1C6FA4;animation:up .4s 2600ms both">نظرت؟ 👆</div>
</div>
{FOOTC}</body>""")
for k,(s,h) in S.items(): (D/f'k{k}.html').write_text(h)
print('ok')
