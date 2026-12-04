import pathlib
src=pathlib.Path('/home/claude/stories/issb/build2.py').read_text()
head=src[:src.index('S={}')]
exec(head.replace("D=pathlib.Path(__file__).parent","D=pathlib.Path('/home/claude/stories/ifrs20')"))
N=3
def prog(k,c): return '<div class="prog">'+''.join(f'<i style="{"background:"+c if i<=k else "background:rgba(0,0,0,.12)"}"></i>' for i in range(1,N+1))+'</div>'
FOOT=FOOT.replace('<span class="ltr">ISSB</span>','<span class="ltr">IFRS 20</span>')
C+="""<style>
@keyframes slam{0%{opacity:0;transform:scale(1.8)}70%{opacity:1;transform:scale(.95)}100%{opacity:1;transform:scale(1)}}
@keyframes zap{0%,100%{opacity:1}50%{opacity:.3}}
@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.yr{border-radius:26px;padding:26px 28px;font-size:38px;font-weight:800;text-align:center;flex:1}
.yr b{display:block;font-size:30px;opacity:.75;margin-bottom:8px}
</style>"""
S={}
S[1]=(8,f"""<body style="background:#101826;color:#fff">{C}<div class="badge ok a" style="animation:pop .4s 100ms both;color:#5be3a0;background:rgba(91,227,160,.12)">✅ مصوب · IASB · مه ۲۰۲۶</div>{prog(1,'#FFD23F')}
<div class="pad" style="top:380px;text-align:center">
  <div class="a" style="font-size:180px;line-height:1.1;animation:pop .35s 0ms both, zap .4s 500ms 3">⚡</div>
  <div class="a h" style="font-size:56px;line-height:1.45;margin-top:20px;animation:up .35s 150ms both">شرکت برق امسال<br><span style="color:#FFD23F">خرج کرده</span> 🔥</div>
  <div class="a h" style="font-size:56px;line-height:1.45;margin-top:14px;animation:up .35s 700ms both">ولی پولش رو <span style="color:#5be3a0">سال بعد</span><br>از قبض‌ها می‌گیره 🧾⏳</div>
  <div class="a" style="font-size:50px;font-weight:900;margin-top:40px;animation:slam .45s 1600ms both">سود امسالش چی میشه؟ 🤔</div>
  <div class="a" style="font-size:36px;color:#aab;margin-top:24px;animation:up .4s 2400ms both">جواب: یه استاندارد کاملاً جدید 👉 <span class="ltr" style="color:#FFD23F">IFRS 20</span></div>
</div>
{FOOT.replace('color:#555','color:#9aa')}</body>""")
S[2]=(8,f"""<body style="background:#FFF8E6;color:#2a1a05">{C}<div class="badge prop a" style="animation:pop .4s 100ms both;color:#b26a00;background:rgba(224,161,0,.14)">💡 مثال فرضی</div>{prog(2,'#E08A00')}
<div class="pad" style="top:360px">
  <div class="a h" style="font-size:54px;text-align:center;animation:up .3s 0ms both">⏱️ مشکل: <span style="color:#D7263D">اختلاف زمانی</span></div>
  <div style="display:flex;gap:22px;margin-top:34px;flex-direction:row">
    <div class="a yr" style="background:#2a1a05;color:#fff;animation:inR .35s 250ms both"><b>امسال</b>هزینه‌ی اضافه‌ی سوخت 🔥</div>
    <div class="a yr" style="background:#fff;border:4px solid #e9d9b5;animation:inR .35s 550ms both"><b>سال‌های بعد</b>تعرفه‌ی بالاتر ⬆️</div>
  </div>
  <div class="a" style="height:10px;background:#E08A00;border-radius:6px;margin-top:22px;transform-origin:right;animation:grow .5s 800ms both"></div>
  <div class="a" style="background:#0a7d4f;color:#fff;border-radius:26px;padding:26px 30px;margin-top:34px;font-size:40px;font-weight:800;line-height:1.6;text-align:center;animation:slam .45s 1400ms both">✅ با IFRS 20: «حق دریافت آینده»<br>همین امسال ثبت میشه<br><span style="font-size:52px;font-weight:900">= دارایی تنظیمی</span></div>
  <div class="a" style="font-size:34px;font-weight:700;text-align:center;margin-top:24px;line-height:1.6;animation:up .4s 2300ms both">و اگه باید بعداً به مشتری <b>پس بده</b>؟<br>👈 <b>بدهی تنظیمی</b> 🔁</div>
</div>
<div class="illw a" style="animation:up .6s 2700ms both"><img src="{img('q_two_men_blue')}" style="width:360px"></div>
{FOOT}</body>""")
S[3]=(8,f"""<body style="background:#EAF2FF;color:#0d1b3a">{C}<div class="badge ok a" style="animation:pop .4s 100ms both;color:#0a7d4f;background:rgba(10,125,79,.1)">✅ اجرا از ۱ ژانویه ۲۰۲۹ · زودتر هم مجاز</div>{prog(3,'#1C8FC4')}
<div class="pad" style="top:360px;text-align:center">
  <div class="a h" style="font-size:52px;line-height:1.45;animation:up .3s 0ms both">مال کیه؟ شرکت‌هایی که<br>ناظر براشون <span style="color:#1C8FC4">تعرفه</span> تعیین می‌کنه</div>
  <div class="a" style="font-size:96px;margin-top:20px;letter-spacing:20px;animation:pop .4s 400ms both">⚡💧🔥</div>
  <div class="a" style="font-size:36px;font-weight:700;margin-top:8px;animation:up .35s 600ms both">برق · آب · گاز</div>
  <div class="a" style="display:inline-block;background:#0d1b3a;color:#fff;border-radius:18px;padding:12px 28px;font-size:34px;font-weight:800;margin-top:26px;animation:up .35s 900ms both">جای <span class="ltr">IFRS 14</span> رو می‌گیره</div>
  <div class="a h" style="font-size:46px;margin-top:44px;animation:up .35s 1400ms both">شرکت‌های برق و آب ما<br>آماده‌ان؟ 😅</div>
  <div style="margin-top:24px">
    <div class="a t" style="background:#2E9E4F;width:230px;height:230px;animation:tile .3s 1700ms both">🟢<span>آره</span></div><div class="a t" style="background:#E08A00;width:230px;height:230px;animation:tile .3s 1900ms both">🤔<span>شاید</span></div><div class="a t" style="background:#D7263D;width:230px;height:230px;animation:tile .3s 2100ms both">😂<span>شوخیه؟</span></div>
  </div>
  <div class="a" style="font-size:38px;font-weight:800;margin-top:26px;animation:pop .4s 2500ms both">ایموجیش رو ریپلای کنید 💬</div>
</div>
{FOOT}</body>""")
for k,(s,h) in S.items(): (D/f'g{k}.html').write_text(h); (D/f'g{k}.sec').write_text(str(s))
print('ok')
