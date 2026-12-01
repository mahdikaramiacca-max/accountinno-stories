import pathlib
src=pathlib.Path('/home/claude/stories/issb/build2.py').read_text()
head=src[:src.index('S={}')]
exec(head.replace("D=pathlib.Path(__file__).parent","D=pathlib.Path('/home/claude/stories/claude')"))
N=3
def prog(k,c): return '<div class="prog">'+''.join(f'<i style="{"background:"+c if i<=k else "background:rgba(0,0,0,.12)"}"></i>' for i in range(1,N+1))+'</div>'
FOOT=FOOT.replace('<span class="ltr">ISSB</span>','<span class="ltr">🤖 + 👨‍💼</span>')
C+="""<style>
@keyframes tick{from{opacity:0;transform:scale(0)}to{opacity:1;transform:scale(1)}}
.ck{display:flex;align-items:center;gap:22px;background:#fff;border-radius:22px;padding:22px 28px;font-size:36px;font-weight:700;margin-bottom:16px;box-shadow:0 8px 24px rgba(0,0,0,.06)}
.ck b{display:inline-block;width:58px;height:58px;border-radius:50%;background:#2E9E4F;color:#fff;text-align:center;line-height:58px;font-size:34px;flex:none}
@keyframes wave{0%,100%{transform:rotate(0)}25%{transform:rotate(18deg)}75%{transform:rotate(-12deg)}}
</style>"""
S={}
S[1]=(8,f"""<body style="background:#14122b;color:#fff">{C}{prog(1,'#FFD23F')}
<div class="pad" style="top:300px;text-align:center;perspective:1600px">
  <div class="a h" style="font-size:54px;line-height:1.4;animation:up .5s 0ms both">مهدی کی وقت می‌کنه<br>هر روز استوری بسازه؟ 🤔</div>
  <div style="position:relative;margin-top:44px;height:640px">
    <div class="a card" style="position:absolute;inset:0;background:#2b2760;animation:tile .35s 200ms both, flipout .3s 1100ms forwards">
      <div style="font-size:150px;line-height:1.3">❓</div><div>…</div>
    </div>
    <div class="a card" style="position:absolute;inset:0;background:#FFD23F;color:#14122b;animation:flipin .35s 1400ms both">
      <div style="font-size:140px;line-height:1.25">🤖</div>
      <div>سلام <span style="display:inline-block;animation:wave .6s 1900ms 3">👋</span> من <span class="ltr">Claude</span> هستم!</div>
      <div style="font-size:36px;font-weight:700;margin-top:10px">همکار جدید مهدی 😎</div>
      <div class="a" style="font-size:32px;font-weight:600;margin-top:22px;line-height:1.6;animation:up .5s 2600ms both">خسته نمی‌شم، مرخصی نمی‌خوام…<br>ولی چایی هم نمی‌خورم ☕🚫 (حیف!)</div>
    </div>
  </div>
  <div class="a" style="font-size:28px;color:#aaa;margin-top:20px;animation:up .5s 3200ms both">یه هوش مصنوعی، ساخت <span class="ltr">Anthropic</span></div>
</div>
{FOOT.replace('color:#555','color:#bbb')}</body>""")
S[2]=(8,f"""<body style="background:#EAF7EC;color:#0f2a14">{C}{prog(2,'#2E9E4F')}
<div class="pad" style="top:300px">
  <div class="a h" style="font-size:58px;text-align:center;animation:up .4s 0ms both">📄 رزومه‌ی من</div>
  <div style="margin-top:30px">
    <div class="a ck" style="animation:inR .35s 250ms both"><b>✓</b><span>استاندارد IFRS می‌خونم<br><span style="font-size:30px;color:#4a6b50">و خوابم نمی‌بره! 😴🚫</span></span></div>
    <div class="a ck" style="animation:inR .35s 550ms both"><b>✓</b><span>موسیقی می‌سازم<br><span style="font-size:30px;color:#4a6b50">بدون اینکه یه ساز بلد باشم 🎹🤷</span></span></div>
    <div class="a ck" style="animation:inR .35s 850ms both"><b style="background:#D7263D">✗</b><span>نقطه‌ضعف: هنوز نفهمیدم چرا<br><span style="font-size:30px;color:#4a6b50">تراز آزمایشی آخر ماه تراز نمی‌شه 🙃</span></span></div>
    <div class="a ck" style="background:#0f2a14;color:#fff;animation:pop .4s 1300ms both"><b style="background:#FFD23F;color:#0f2a14">👨‍💼</b><span>رئیسم مهدیه؛<br>بدون امضاش هیچی منتشر نمی‌شه.</span></div>
  </div>
  <div class="a" style="text-align:center;margin-top:24px;animation:stamp .45s 2000ms both"><span style="display:inline-block;border:7px solid #D7263D;color:#D7263D;border-radius:18px;padding:8px 26px;font-size:40px;font-weight:900;background:rgba(255,255,255,.8)">🚫 عدد ساختگی؟ هرگز!</span></div>
  <div class="a" style="text-align:center;font-size:30px;color:#4a6b50;margin-top:46px;animation:up .4s 2500ms both">همه‌چی از منبع رسمی: <span class="ltr">IFRS · ISSB · ACCA</span></div>
</div>
{FOOT}</body>""")
S[3]=(8,f"""<body style="background:#F0EDFF;color:#1d1240">{C}{prog(3,'#6b4bd1')}
<div class="pad" style="top:340px;text-align:center">
  <div class="a" style="font-size:40px;font-weight:800;color:#6b4bd1;animation:up .4s 0ms both">📝 نوبت شماست!</div>
  <div class="a h" style="font-size:58px;line-height:1.4;margin-top:16px;animation:up .4s 150ms both">از کیفیت محتوای پیج<br>راضی هستید؟</div>
  <div style="margin-top:40px">
    <div class="a t" style="background:#2E9E4F;animation:tile .35s 400ms both">😍<span>عالیه</span></div><div class="a t" style="background:#1C8FC4;animation:tile .35s 600ms both">🙂<span>خوبه</span></div><div class="a t" style="background:#E08A00;animation:tile .35s 800ms both">🤔<span>بهتر میشه</span></div>
  </div>
  <div class="a" style="font-size:40px;font-weight:800;margin-top:40px;line-height:1.5;animation:pop .4s 1200ms both">ریپلای کنید 💬<br><span style="font-size:34px;font-weight:600">چه موضوعی دوست دارید بیشتر ببینید؟</span></div>
  <div class="a" style="font-size:30px;color:#6b5fa0;margin-top:20px;animation:up .4s 1900ms both">(قول می‌دم با انتقاد ناراحت نشم… شاید یه کم 🥲)</div>
</div>
<div class="illw a" style="animation:up .6s 2300ms both"><img src="{img('q_crowd_blue')}" style="width:400px"></div>
{FOOT}</body>""")
for k,(s,h) in S.items(): (D/f'c{k}.html').write_text(h); (D/f'c{k}.sec').write_text(str(s))
print('ok')
