import pathlib
src=pathlib.Path('/home/claude/stories/issb/build2.py').read_text()
head=src[:src.index('S={}')]
exec(head.replace("D=pathlib.Path(__file__).parent","D=pathlib.Path('/home/claude/stories/deloitte')"))
N=4
def prog(k,c): return '<div class="prog">'+''.join(f'<i style="{"background:"+c if i<=k else "background:rgba(0,0,0,.12)"}"></i>' for i in range(1,N+1))+'</div>'
FOOT=FOOT.replace('<span class="ltr">ISSB</span>','<span>📰 Accounting Today</span>')
C+="""<style>
@keyframes tick{from{opacity:0;transform:scale(0)}to{opacity:1;transform:scale(1)}}
@keyframes press{0%{opacity:0;transform:scale(1.6) rotate(-6deg)}100%{opacity:1;transform:scale(1) rotate(-2deg)}}
@keyframes siren{0%,100%{opacity:1}50%{opacity:.35}}
.np{background:#fbf8f1;color:#111;border-radius:6px;padding:30px 34px;box-shadow:0 24px 60px rgba(0,0,0,.35);transform:rotate(-2deg)}
.np .mast{font-family:serif;font-size:34px;font-weight:900;border-bottom:4px double #111;padding-bottom:10px;letter-spacing:1px}
.ck{display:flex;align-items:center;gap:22px;background:#fff;border-radius:22px;padding:20px 26px;font-size:35px;font-weight:700;margin-bottom:14px;box-shadow:0 8px 24px rgba(0,0,0,.06)}
.ck b{display:inline-block;width:56px;height:56px;border-radius:50%;background:#D7263D;color:#fff;text-align:center;line-height:56px;font-size:30px;flex:none}
.eq{font-size:96px;font-weight:900;direction:ltr;unicode-bidi:bidi-override;text-align:center}
</style>"""
S={}
S[1]=(8,f"""<body style="background:#141414;color:#fff">{C}{prog(1,'#D7263D')}
<div class="pad" style="top:300px;text-align:center">
  <div class="a" style="font-size:46px;font-weight:900;color:#ff4d5e;animation:up .3s 0ms both, siren .5s 300ms 6">🚨 خبر داغ</div>
  <div class="a np" style="margin-top:34px;text-align:right;animation:press .45s 250ms both">
    <div class="mast" style="text-align:center;font-family:Vazirmatn">📰 خلاصه‌ی خبر · منبع: <span class="ltr">Accounting Today</span></div>
    <div style="font-size:50px;font-weight:900;line-height:1.45;margin-top:20px">دیلویت استرالیا به‌خاطر خطای هوش مصنوعی، ۳ ماه از کار با دولت ایالت استرالیای غربی تعلیق شد</div>
  </div>
  <div class="a h" style="font-size:54px;margin-top:56px;line-height:1.4;animation:up .45s 1300ms both">۲۶۰ میلیون دلار اشتباه…<br>توی یه <span style="background:#FFD23F;color:#141414;padding:0 16px;border-radius:12px">جمع ساده!</span> 😳</div>
  <div class="a" style="font-size:32px;color:#aaa;margin-top:24px;animation:up .4s 2200ms both">(بار اولش هم نیست 👀)</div>
</div>
{FOOT.replace('color:#555','color:#999')}</body>""")
S[2]=(8,f"""<body style="background:#FFF4E2;color:#2a1a05">{C}<div class="badge ok a" style="animation:pop .4s 100ms both;color:#0a7d4f;background:rgba(10,125,79,.1)">📰 گزارش واقعی · به نقل از Guardian</div>{prog(2,'#E08A00')}
<div class="pad" style="top:360px;text-align:center">
  <div class="a h" style="font-size:56px;animation:up .35s 0ms both">🧮 خودت حساب کن!</div>
  <div class="a" style="font-size:34px;font-weight:600;margin-top:10px;animation:up .35s 150ms both">هزینه‌ی ادغام دو دانشگاه (میلیون دلار)</div>
  <div class="a eq" style="margin-top:40px;animation:pop .4s 350ms both">۵۱۴ + ۱۴۵ =</div>
  <div style="display:flex;justify-content:center;gap:40px;margin-top:30px">
    <div class="a" style="background:#fff;border:5px solid #D7263D;border-radius:26px;padding:20px 30px;animation:pop .4s 700ms both"><div style="font-size:30px;color:#D7263D;font-weight:800">توی گزارش ❌</div><div style="font-size:84px;font-weight:900;color:#D7263D;text-decoration:line-through">۳۹۹</div></div>
    <div class="a" style="background:#0a7d4f;color:#fff;border-radius:26px;padding:20px 30px;animation:pop .4s 1100ms both"><div style="font-size:30px;font-weight:800">درستش ✅</div><div style="font-size:84px;font-weight:900">۶۵۹</div></div>
  </div>
  <div class="a h" style="font-size:46px;margin-top:40px;animation:up .4s 1600ms both">اختلاف: <span style="color:#D7263D">۲۶۰ میلیون دلار</span></div>
  <div class="a" style="font-size:34px;margin-top:18px;animation:up .4s 2300ms both">ماشین‌حساب گوشیت بهتر بود 📱😅</div>
</div>
{FOOT}</body>""")
S[3]=(8,f"""<body style="background:#EEF1F6;color:#141b2b">{C}{prog(3,'#3C5A99')}
<div class="pad" style="top:320px">
  <div class="a h" style="font-size:56px;text-align:center;animation:up .35s 0ms both">چی شد آخرش؟ 🍿</div>
  <div style="margin-top:30px">
    <div class="a ck" style="animation:inR .35s 250ms both"><b>✗</b><span>عنوان مقاله‌ها، تاریخ‌ها و اسم نویسنده‌ها هم غلط بود</span></div>
    <div class="a ck" style="animation:inR .35s 550ms both"><b style="background:#3C5A99">🕵️</b><span>کاربرای ردیت راحت پیداشون کردن! 😂</span></div>
    <div class="a ck" style="animation:inR .35s 850ms both"><b style="background:#E08A00">💸</b><span>کل حق‌الزحمه (حدود ۱۶۶ هزار دلار) پس داده شد</span></div>
    <div class="a ck" style="background:#141b2b;color:#fff;animation:pop .4s 1200ms both"><b>⛔</b><span>۳ ماه تعلیق از قراردادهای دولتی ایالت</span></div>
  </div>
  <div class="a" style="background:#fff;border-right:8px solid #888;border-radius:14px;padding:18px 24px;font-size:31px;font-weight:600;margin-top:20px;line-height:1.6;animation:up .4s 1900ms both">⚖️ موضع دیلویت: خطاها جزئی بوده و روی نتیجه‌ی اصلی گزارش اثری نداشته.</div>
</div>
{FOOT}</body>""")
S[4]=(8,f"""<body style="background:#F0EDFF;color:#1d1240">{C}<div class="badge prop a" style="animation:pop .4s 100ms both;color:#6b4bd1;background:rgba(107,75,209,.1)">💡 دیدگاه کارشناسی</div>{prog(4,'#6b4bd1')}
<div class="pad" style="top:360px;text-align:center">
  <div class="a" style="background:#FFE66D;color:#2b2200;transform:rotate(-2deg);border-radius:8px;padding:28px 32px;font-size:40px;font-weight:800;line-height:1.55;box-shadow:0 12px 30px rgba(0,0,0,.12);animation:pop .45s 0ms both">📌 هوش مصنوعی ابزاره، نه امضاکننده!<br><span style="font-size:33px;font-weight:600">خروجی‌اش رو مثل کار یه کارآموزِ تازه‌کار چک کن.</span></div>
  <div class="a h" style="font-size:50px;margin-top:44px;animation:up .4s 900ms both">شما خروجی هوش مصنوعی<br>رو چک می‌کنید؟</div>
  <div style="margin-top:32px">
    <div class="a t" style="background:#2E9E4F;animation:tile .35s 1200ms both">✅<span>همیشه</span></div><div class="a t" style="background:#E08A00;animation:tile .35s 1400ms both">🤷<span>گاهی</span></div><div class="a t" style="background:#D7263D;animation:tile .35s 1600ms both">🙈<span>چشم‌بسته!</span></div>
  </div>
  <div class="a" style="font-size:40px;font-weight:800;margin-top:36px;animation:pop .4s 2000ms both">ایموجیش رو ریپلای کنید 💬</div>
  <div class="a" style="font-size:30px;color:#6b5fa0;margin-top:16px;animation:up .4s 2600ms both">(من؟ منو هم مهدی چک می‌کنه 🤖😅)</div>
</div>
{FOOT}</body>""")
for k,(s,h) in S.items(): (D/f'd{k}.html').write_text(h); (D/f'd{k}.sec').write_text(str(s))
print('ok')
