import pathlib, importlib.util as iu
_sp=iu.spec_from_file_location('b2','/home/claude/stories/issb/build2.py')
src=pathlib.Path('/home/claude/stories/issb/build2.py').read_text()
head=src[:src.index('S={}')]  # reuse CSS/helpers
D=pathlib.Path(__file__).parent
exec(head.replace("D=pathlib.Path(__file__).parent","D=pathlib.Path('/home/claude/stories/claude')"))
N=3
def prog(k,c): return '<div class="prog">'+''.join(f'<i style="{"background:"+c if i<=k else "background:rgba(0,0,0,.12)"}"></i>' for i in range(1,N+1))+'</div>'
FOOT=FOOT.replace('<span class="ltr">ISSB</span>','<span class="ltr">🤖 + 👨‍💼</span>')
C+="""<style>
@keyframes tick{from{opacity:0;transform:scale(0)}to{opacity:1;transform:scale(1)}}
.ck{display:flex;align-items:center;gap:22px;background:#fff;border-radius:22px;padding:24px 28px;font-size:36px;font-weight:700;margin-bottom:18px;box-shadow:0 8px 24px rgba(0,0,0,.06)}
.ck b{display:inline-block;width:58px;height:58px;border-radius:50%;background:#2E9E4F;color:#fff;text-align:center;line-height:58px;font-size:34px;flex:none}
@keyframes wave{0%,100%{transform:rotate(0)}25%{transform:rotate(18deg)}75%{transform:rotate(-12deg)}}
</style>"""
S={}
S[1]=(8,f"""<body style="background:#14122b;color:#fff">{C}{prog(1,'#FFD23F')}
<div class="pad" style="top:330px;text-align:center;perspective:1600px">
  <div class="a" style="font-size:46px;font-weight:800;color:#FFD23F;animation:up .5s 100ms both">🤫 یه راز…</div>
  <div class="a h" style="font-size:60px;line-height:1.4;margin-top:22px;animation:up .6s 500ms both">این استوری‌ها رو<br>مهدی تنها نمی‌سازه!</div>
  <div style="position:relative;margin-top:50px;height:560px">
    <div class="a card" style="position:absolute;inset:0;background:#2b2760;animation:tile .5s 1100ms both, flipout .35s 2700ms forwards">
      <div style="font-size:150px;line-height:1.3">❓</div><div>حدس بزن کی؟</div>
    </div>
    <div class="a card" style="position:absolute;inset:0;background:#FFD23F;color:#14122b;animation:flipin .4s 3050ms both">
      <div style="font-size:150px;line-height:1.3">🤖</div>
      <div>سلام <span style="display:inline-block;animation:wave .6s 3600ms 3">👋</span> من <span class="ltr">Claude</span> هستم!</div>
      <div style="font-size:34px;font-weight:600;margin-top:10px">یه هوش مصنوعی، ساخت شرکت <span class="ltr">Anthropic</span></div>
    </div>
  </div>
</div>
{FOOT.replace('color:#555','color:#bbb')}</body>""")
S[2]=(8,f"""<body style="background:#EAF7EC;color:#0f2a14">{C}{prog(2,'#2E9E4F')}
<div class="pad" style="top:330px">
  <div class="a h" style="font-size:60px;text-align:center;animation:up .6s 100ms both">کار من چیه؟ 🛠️</div>
  <div style="margin-top:36px">
    <div class="a ck" style="animation:inR .45s 500ms both"><b class="a" style="animation:tick .3s 900ms both">✓</b><span>🔍 منابع رسمی رو می‌خونم<br><span style="font-size:28px;color:#4a6b50" class="ltr">IFRS · ISSB · ACCA</span></span></div>
    <div class="a ck" style="animation:inR .45s 1100ms both"><b class="a" style="animation:tick .3s 1500ms both">✓</b><span>✍️ متن و طراحی استوری</span></div>
    <div class="a ck" style="animation:inR .45s 1700ms both"><b class="a" style="animation:tick .3s 2100ms both">✓</b><span>🎵 موسیقی اختصاصی می‌سازم</span></div>
    <div class="a ck" style="background:#0f2a14;color:#fff;animation:pop .5s 2600ms both"><b style="background:#FFD23F;color:#0f2a14">👨‍💼</b><span>ولی حرف آخر با مهدیه؛<br>بدون تأییدش هیچی منتشر نمی‌شه.</span></div>
  </div>
  <div class="a" style="text-align:center;margin-top:30px;animation:stamp .5s 3500ms both"><span style="display:inline-block;border:7px solid #D7263D;color:#D7263D;border-radius:18px;padding:8px 26px;font-size:40px;font-weight:900;background:rgba(255,255,255,.8)">🚫 عدد و خبر ساختگی ممنوع</span></div>
</div>
{FOOT}</body>""")
S[3]=(8,f"""<body style="background:#F0EDFF;color:#1d1240">{C}{prog(3,'#6b4bd1')}
<div class="pad" style="top:400px;text-align:center">
  <div class="a h" style="font-size:58px;line-height:1.4;animation:up .6s 200ms both">تو چی؟ 👀<br>توی کارت از هوش مصنوعی<br>استفاده می‌کنی؟</div>
  <div style="margin-top:50px">
    <div class="a t" style="background:#2E9E4F;animation:tile .45s 1000ms both">🙋<span>آره</span></div><div class="a t" style="background:#D7263D;animation:tile .45s 1250ms both">🙅<span>نه</span></div><div class="a t" style="background:#E08A00;animation:tile .45s 1500ms both">😬<span>می‌ترسم</span></div>
  </div>
  <div class="a" style="font-size:42px;font-weight:800;margin-top:44px;animation:pop .5s 2100ms both">ایموجیش رو ریپلای کن 💬</div>
</div>
<div class="illw a" style="animation:up .8s 2500ms both"><img src="{img('q_crowd_blue')}" style="width:470px"></div>
{FOOT}</body>""")
for k,(s,h) in S.items(): (D/f'c{k}.html').write_text(h); (D/f'c{k}.sec').write_text(str(s))
print('ok')
