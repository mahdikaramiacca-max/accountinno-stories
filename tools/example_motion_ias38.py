import pathlib, sys, importlib.util as iu
sys.path.insert(0,'/home/claude/stories/v')
_sp=iu.spec_from_file_location('c2b','/home/claude/stories/crypto2/b.py'); base=iu.module_from_spec(_sp); _sp.loader.exec_module(base)
D=pathlib.Path(__file__).parent; P=pathlib.Path('/home/claude/accountinno-stories/photos/illustrations')
def img(n): return (P/f'{n}.png').resolve().as_uri()
ME=pathlib.Path('/home/claude/stories/v/me.jpg').resolve().as_uri()
C=base.C+"""<style>
.illw{position:absolute;left:0;right:0;bottom:230px;text-align:center}.illw img{display:inline-block}
.ava{width:120px;height:120px;border-radius:50%;object-fit:cover;object-position:50% 15%;border:5px solid #fff;box-shadow:0 6px 20px rgba(0,0,0,.2)}
.reveal{animation:pop .7s both}
@keyframes cover{to{opacity:0;transform:scale(.6)}}
</style>"""
N=4
def prog(k,c): return '<div class="prog">'+''.join(f'<i style="{"background:"+c if i<=k else "background:rgba(0,0,0,.12)"}"></i>' for i in range(1,N+1))+'</div>'
FOOTD='<div class="foot a" style="animation:up .6s 300ms both;color:#555"><span>مهدی کرمی · ACCA · CMA</span><span class="ltr">@accountinno</span></div>'
S={}
S[1]=(10,f"""<body style="background:#FFF1EC;color:#2a1410">{C}{prog(1,'#E8574A')}
<div class="pad" style="top:300px">
  <div class="a" style="display:inline-block;background:#2a1410;color:#FFD23F;font-size:40px;font-weight:800;padding:12px 30px;border-radius:40px;animation:inR .6s 100ms both">🎙️ مهدی می‌گه:</div>
  <div class="a h" style="font-size:66px;line-height:1.4;margin-top:30px;animation:up .8s 600ms both">۱۰ سال برای برندت<br>زحمت کشیدی…<br>توی ترازنامه چقدر <span style="color:#E8574A">ارزش</span> داره؟ 🤔</div>
</div>
<div class="illw a" style="animation:up .9s 1400ms both"><img src="{img('q_man_shrug_red')}" style="width:646px"></div>
{FOOTD}</body>""")
S[2]=(11,f"""<body style="background:#EAF3FF;color:#0d2140">{C}<div class="badge ok a" style="animation:pop .5s 3800ms both;color:#0a7d4f;background:rgba(10,125,79,.1)">✅ مصوب · IAS 38 بند ۶۳</div>{prog(2,'#1C6DD0')}
<div class="pad" style="top:360px">
  <div class="a h" style="font-size:58px;line-height:1.35;animation:up .8s 200ms both">برندی که <span style="color:#1C6DD0">خودت</span> ساختی:</div>
  <div style="margin-top:40px;display:flex;flex-direction:column;gap:22px">
    <div class="a opt" style="background:#fff;color:#0d2140;border-color:#c9dcf5;animation:inR .5s 700ms both, cover .4s 3400ms forwards">📈 ارزش بازارش</div>
    <div class="a opt" style="background:#fff;color:#0d2140;border-color:#c9dcf5;animation:inR .5s 1000ms both, cover .4s 3500ms forwards">📣 جمع هزینه‌ی تبلیغات</div>
    <div class="a opt" style="background:#1C6DD0;color:#fff;border-color:#1C6DD0;animation:inR .5s 1300ms both, pulse .6s 3400ms 2">0️⃣ صفر!</div>
  </div>
  <div class="a h" style="font-size:56px;margin-top:40px;animation:pop .7s 3900ms both">جواب: <span style="color:#1C6DD0">صفر 😱</span></div>
  <div class="a p" style="font-size:34px;margin-top:16px;animation:up .6s 4500ms both">برند، سرعنوان و فهرست مشتریانِ «ساخت داخل» دارایی شناسایی نمی‌شن.</div>
</div>
<div class="illw a" style="animation:up .9s 4800ms both"><img src="{img('q_woman_magnifier_blue')}" style="width:476px"></div>
{FOOTD}</body>""")
S[3]=(10,f"""<body style="background:#FFF6E0;color:#2a1d05">{C}<div class="badge ok a" style="animation:pop .5s 100ms both;color:#0a7d4f;background:rgba(10,125,79,.1)">✅ مصوب · IFRS 3 و IAS 38</div>{prog(3,'#E0A100')}
<div class="pad" style="top:360px">
  <div class="a h" style="font-size:60px;line-height:1.35;animation:up .8s 200ms both">ولی اگه یه شرکت دیگه<br>همون برند رو <span style="color:#E0A100">بخره</span>؟ 🤯</div>
  <div style="display:flex;gap:24px;margin-top:46px">
    <div class="a box" style="flex:1;text-align:center;background:#fff;border:3px solid #eadcb6;animation:pop .6s 1100ms both"><div style="font-size:32px">برند در دست تو</div><div style="font-size:84px;font-weight:900;color:#999">۰</div></div>
    <div class="a box" style="flex:1;text-align:center;background:#2a1d05;color:#FFC94A;animation:pop .6s 1700ms both"><div style="font-size:32px;color:#fff">در دست خریدار</div><div style="font-size:84px;font-weight:900"><span data-from="0" data-to="40" data-start="1800" data-dur="1200">۰</span></div><div style="font-size:28px;color:#fff">میلیارد ریال</div></div>
  </div>
  <div class="a p" style="font-size:33px;margin-top:30px;animation:up .6s 3000ms both">در ترکیب تجاری، برند خریداری‌شده به <b>ارزش منصفانه</b> ثبت میشه. (مثال فرضی)</div>
</div>
<div class="illw a" style="animation:up .9s 3400ms both"><img src="{img('q_man_magnifier_wink')}" style="width:425px"></div>
{FOOTD}</body>""")
S[4]=(11,f"""<body style="background:#F3EEFF;color:#1d1240">{C}<div class="badge prop a" style="animation:pop .5s 100ms both;color:#6b4bd1;background:rgba(107,75,209,.1)">⏳ در دست بررسی · IASB نوامبر ۲۰۲۶</div>{prog(4,'#6b4bd1')}
<div class="pad" style="top:385px;text-align:center">
  <div class="a h" style="font-size:52px;line-height:1.45;animation:up .8s 200ms both">📌 یادت بمونه:<br>«بسازی ← صفر · بخری ← ثبت»</div>
  <div class="a p" style="font-size:34px;margin-top:26px;animation:up .7s 1000ms both">ولی شاید عوض بشه! IASB کار روی دو بخش IAS 38 رو شروع کرده:</div>
  <div class="a box" style="background:#fff;border:3px solid #ddd2fb;font-size:36px;font-weight:700;margin-top:18px;animation:inR .5s 1700ms both">📝 بهبود الزامات افشای نامشهودها</div>
  <div class="a box" style="background:#fff;border:3px solid #ddd2fb;font-size:36px;font-weight:700;margin-top:14px;animation:inR .5s 2100ms both">🔍 بازنگری هدفمند الزامات «شناخت»</div>
  <div class="a" style="display:inline-block;background:#FFD23F;color:#1d1240;font-size:36px;font-weight:800;padding:10px 26px;border-radius:40px;margin-top:34px;animation:pop .6s 3000ms both">🎙️ مهدی می‌پرسه:</div>
  <div class="a h" style="font-size:46px;margin-top:14px;animation:up .7s 3300ms both">برندِ ساخت خود شرکت<br>باید توی ترازنامه بیاد؟</div>
  <div class="a" style="font-size:42px;font-weight:800;margin-top:18px;animation:up .6s 3900ms both">✅ آره · ❌ نه — ریپلای کن 💬</div>
</div>
<div class="illw a" style="animation:up .9s 4300ms both"><img src="{img('q_four_purple')}" style="width:420px"></div>
{FOOTD}</body>""")
for k,(s,h) in S.items(): (D/f's{k}.html').write_text(h); (D/f's{k}.sec').write_text(str(s))
