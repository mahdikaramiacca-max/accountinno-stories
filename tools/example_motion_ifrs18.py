import pathlib
src=pathlib.Path('/home/claude/stories/issb/build2.py').read_text()
head=src[:src.index('S={}')]
exec(head.replace("D=pathlib.Path(__file__).parent","D=pathlib.Path('/home/claude/stories/ifrs18')"))
N=3
def prog(k,c): return '<div class="prog">'+''.join(f'<i style="{"background:"+c if i<=k else "background:rgba(0,0,0,.12)"}"></i>' for i in range(1,N+1))+'</div>'
FOOT=FOOT.replace('<span class="ltr">ISSB</span>','<span class="ltr">IFRS 18</span>')
C+="""<style>
@keyframes slam{0%{opacity:0;transform:scale(1.8)}70%{opacity:1;transform:scale(.95)}100%{opacity:1;transform:scale(1)}}
@keyframes wob{0%,100%{transform:rotate(0)}25%{transform:rotate(-6deg)}75%{transform:rotate(6deg)}}
.cat{border-radius:22px;padding:22px 26px;font-size:40px;font-weight:800;color:#fff;margin-bottom:16px;display:flex;justify-content:space-between;align-items:center}
.sub{border:5px dashed #1d1240;border-radius:22px;padding:20px 26px;font-size:40px;font-weight:900;margin-bottom:16px;background:#FFD23F;color:#1d1240;display:flex;justify-content:space-between;align-items:center}
</style>"""
S={}
S[1]=(8,f"""<body style="background:#101826;color:#fff">{C}<div class="badge ok a" style="animation:pop .4s 100ms both;color:#5be3a0;background:rgba(91,227,160,.12)">✅ مصوب · اجباری از ۱ ژانویه ۲۰۲۷</div>{prog(1,'#5be3a0')}
<div class="pad" style="top:390px;text-align:center">
  <div class="a" style="font-size:44px;font-weight:800;color:#FFD23F;animation:up .3s 0ms both">⏳ شمارش معکوس</div>
  <div class="a" style="font-size:250px;font-weight:900;line-height:1.1;margin-top:10px;animation:pop .3s 100ms both"><span data-from="365" data-to="29" data-start="150" data-dur="1300">29</span></div>
  <div class="a" style="font-size:50px;font-weight:800;animation:up .3s 300ms both">روز تا اجرای <span class="ltr" style="color:#5be3a0">IFRS 18</span></div>
  <div class="a h" style="font-size:52px;line-height:1.45;margin-top:50px;animation:up .4s 1500ms both">صورت سود و زیانی که می‌شناختی<br>داره عوض میشه! 😱</div>
  <div class="a" style="font-size:38px;margin-top:30px;animation:slam .45s 2300ms both"><span class="ltr">IAS 1</span> بازنشسته میشه <span style="display:inline-block;animation:wob .5s 2800ms 4">👴🎉</span></div>
</div>
{FOOT.replace('color:#555','color:#9aa')}</body>""")
S[2]=(8,f"""<body style="background:#F3F6FB;color:#1d1240">{C}{prog(2,'#3C5A99')}
<div class="pad" style="top:320px">
  <div class="a h" style="font-size:54px;text-align:center;animation:up .3s 0ms both">🧾 صورت سود و زیانِ جدید</div>
  <div class="a" style="font-size:34px;text-align:center;margin-top:8px;font-weight:600;animation:up .3s 100ms both">درآمد و هزینه‌ها میرن توی ۳ دسته‌ی اصلی:</div>
  <div style="margin-top:30px">
    <div class="a cat" style="background:#2E9E4F;animation:inR .3s 300ms both"><span>🏭 عملیاتی</span></div>
    <div class="a sub" style="animation:slam .45s 1300ms both"><span>= سود عملیاتی</span><span style="font-size:32px;background:#D7263D;color:#fff;padding:4px 16px;border-radius:12px">اجباری!</span></div>
    <div class="a cat" style="background:#1C8FC4;animation:inR .3s 600ms both"><span>📈 سرمایه‌گذاری</span></div>
    <div class="a cat" style="background:#6b4bd1;animation:inR .3s 900ms both"><span>🏦 تأمین مالی</span></div>
  </div>
  <div class="a" style="font-size:38px;font-weight:700;text-align:center;margin-top:30px;line-height:1.55;animation:up .4s 2000ms both">دیگه هر شرکت «سود عملیاتی» رو<br>به سلیقه‌ی خودش حساب نمی‌کنه 😏</div>
  <div class="a" style="font-size:30px;color:#556;text-align:center;margin-top:14px;animation:up .4s 2600ms both">هدف: مقایسه‌پذیری بیشتر بین شرکت‌ها</div>
</div>
<div class="illw a" style="animation:up .6s 2900ms both"><img src="{img('q_woman_laptop_yellow')}" style="width:340px"></div>
{FOOT}</body>""")
S[3]=(8,f"""<body style="background:#FFF4E2;color:#2a1a05">{C}{prog(3,'#E08A00')}
<div class="pad" style="top:300px;text-align:center">
  <div class="a h" style="font-size:50px;line-height:1.45;animation:up .3s 0ms both">اون «سود تعدیل‌شده»ی معروف<br>توی گزارش مدیریت؟ 🤥</div>
  <div class="a" style="background:#fff;border-radius:24px;padding:26px 30px;margin-top:28px;font-size:36px;font-weight:700;line-height:1.7;text-align:right;box-shadow:0 10px 30px rgba(0,0,0,.08);animation:pop .4s 500ms both">
    حالا اسمش <span class="ltr">MPM</span>ـه و باید:<br>
    📐 بگی چطوری حسابش کردی<br>
    🔗 ربطش به صورت سود و زیان رو نشون بدی<br>
    🔍 بره زیر ذره‌بین حسابرس!
  </div>
  <div class="a h" style="font-size:46px;margin-top:40px;animation:up .4s 1500ms both">شرکت شما آماده‌ست؟</div>
  <div style="margin-top:24px">
    <div class="a t" style="background:#2E9E4F;width:230px;height:230px;animation:tile .3s 1800ms both">🟢<span>آره</span></div><div class="a t" style="background:#E08A00;width:230px;height:230px;animation:tile .3s 2000ms both">🛠️<span>داریم میریم</span></div><div class="a t" style="background:#D7263D;width:230px;height:230px;animation:tile .3s 2200ms both">😅<span>IFRS چی؟</span></div>
  </div>
  <div class="a" style="font-size:38px;font-weight:800;margin-top:28px;animation:pop .4s 2600ms both">ایموجیش رو ریپلای کنید 💬</div>
</div>
<div class="illw a" style="animation:up .6s 3000ms both"><img src="{img('q_man_magnifier_wink')}" style="width:330px"></div>
{FOOT}</body>""")
for k,(s,h) in S.items(): (D/f'f{k}.html').write_text(h); (D/f'f{k}.sec').write_text(str(s))
print('ok')
