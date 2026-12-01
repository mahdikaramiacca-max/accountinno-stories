import pathlib, sys, importlib.util as iu
_sp=iu.spec_from_file_location('c2b','/home/claude/stories/crypto2/b.py'); base=iu.module_from_spec(_sp); _sp.loader.exec_module(base)
D=pathlib.Path(__file__).parent; P=pathlib.Path('/home/claude/accountinno-stories/photos/illustrations')
def img(n): return (P/f'{n}.png').resolve().as_uri()
C=base.C+"""<style>
.illw{position:absolute;left:0;right:0;bottom:230px;text-align:center}.illw img{display:inline-block}
.pill{display:inline-block;font-size:38px;font-weight:800;padding:10px 28px;border-radius:40px}
@keyframes cover{to{opacity:0;transform:scale(.6)}}
</style>"""
N=4
def prog(k,c): return '<div class="prog">'+''.join(f'<i style="{"background:"+c if i<=k else "background:rgba(0,0,0,.12)"}"></i>' for i in range(1,N+1))+'</div>'
FOOT='<div class="foot a" style="animation:up .6s 300ms both;color:#555"><span>مهدی کرمی · <span class="ltr">@accountinno</span></span><span class="ltr">ISSB</span></div>'
S={}
S[1]=(8,f"""<body style="background:#EAF7EC;color:#0f2a14">{C}{prog(1,'#2E9E4F')}
<div class="pad" style="top:330px">
  <div class="a pill" style="background:#0f2a14;color:#FFD23F;animation:inR .5s 100ms both">🎙️ مهدی می‌گه:</div>
  <div class="a h" style="font-size:70px;line-height:1.4;margin-top:30px;animation:up .7s 450ms both">اگه فردا <span style="color:#2E9E4F">زنبورها</span> نباشن 🐝<br>سود کدوم شرکت‌ها<br>کم میشه؟ 🤔</div>
  <div class="a p" style="font-size:38px;margin-top:26px;animation:up .6s 1500ms both">ISSB برای همین سؤال یه پیش‌نویس داده 👇</div>
</div>
<div class="illw a" style="animation:up .8s 1100ms both"><img src="{img('q_bearded_globe')}" style="width:560px"></div>
{FOOT}</body>""")
S[2]=(8,f"""<body style="background:#E6F4FA;color:#08283a">{C}<div class="badge prop a" style="animation:pop .5s 100ms both;color:#b26a00;background:rgba(224,161,0,.14)">📝 پیش‌نویس · ISSB · ۲۲ اکتبر ۲۰۲۶</div>{prog(2,'#1C8FC4')}
<div class="pad" style="top:370px">
  <div class="a h" style="font-size:58px;line-height:1.35;animation:up .7s 200ms both">افشای ریسک‌های<br><span style="color:#1C8FC4">مرتبط با طبیعت</span> 🌿</div>
  <div class="a p" style="font-size:36px;margin-top:18px;animation:up .6s 700ms both">وابستگی شرکت به طبیعت = ریسک مالی. مثال‌های خود ISSB:</div>
  <div style="margin-top:26px;display:flex;flex-direction:column;gap:18px">
    <div class="a opt" style="background:#fff;color:#08283a;border-color:#bfe2f2;animation:inR .45s 1200ms both">💧 آب برای تولید</div>
    <div class="a opt" style="background:#fff;color:#08283a;border-color:#bfe2f2;animation:inR .45s 1500ms both">🚢 رودخونه برای حمل‌ونقل</div>
    <div class="a opt" style="background:#fff;color:#08283a;border-color:#bfe2f2;animation:inR .45s 1800ms both">🐝 زنبور برای گرده‌افشانی</div>
  </div>
</div>
{FOOT}</body>""")
S[3]=(8,f"""<body style="background:#FFF4E2;color:#2a1a05">{C}{prog(3,'#E08A00')}
<div class="pad" style="top:360px">
  <div class="a pill" style="background:#2a1a05;color:#FFD23F;animation:inR .5s 100ms both">🎙️ مهدی می‌پرسه:</div>
  <div class="a h" style="font-size:62px;line-height:1.35;margin-top:24px;animation:up .7s 400ms both">یعنی از فردا<br>اجباریه؟ 😰</div>
  <div style="margin-top:30px;display:flex;flex-direction:column;gap:18px">
    <div class="a opt" style="background:#fff;color:#2a1a05;border-color:#f0dcb5;animation:inR .45s 900ms both, cover .35s 2500ms forwards">الف) آره، استاندارد جدیده</div>
    <div class="a opt" style="background:#E08A00;color:#fff;border-color:#E08A00;animation:inR .45s 1150ms both, pulse .5s 2500ms 2">ب) نه! «بیانیه‌ی رویه»‌ست</div>
  </div>
  <div class="a p" style="font-size:35px;margin-top:28px;animation:up .6s 3000ms both">Practice Statement، نه Standard. برای ادعای انطباق با استانداردهای ISSB الزامی نیست. (فعلاً!)</div>
</div>
<div class="illw a" style="animation:up .8s 3400ms both"><img src="{img('q_woman_laptop_yellow')}" style="width:400px"></div>
{FOOT}</body>""")
S[4]=(8,f"""<body style="background:#F0EDFF;color:#1d1240">{C}<div class="badge ok a" style="animation:pop .5s 100ms both;color:#0a7d4f;background:rgba(10,125,79,.1)">✅ مصوب · IFRS S1 &nbsp;|&nbsp; 📝 مهلت نظر: ۱۹ فوریه ۲۰۲۷</div>{prog(4,'#6b4bd1')}
<div class="pad" style="top:380px;text-align:center">
  <div class="a h" style="font-size:50px;line-height:1.45;animation:up .7s 200ms both">📌 یادت بمونه:</div>
  <div class="a p" style="font-size:38px;margin-top:14px;animation:up .6s 600ms both">IFRS S1 همین حالا هم ریسک‌های <b>بااهمیتِ</b> طبیعت رو می‌خواد؛ پیش‌نویس جدید فقط می‌گه <b>چطوری</b> گزارششون کنی.</div>
  <div class="a pill" style="background:#FFD23F;color:#1d1240;margin-top:36px;animation:pop .5s 1600ms both">🎙️ مهدی می‌پرسه:</div>
  <div class="a h" style="font-size:48px;margin-top:14px;animation:up .6s 1900ms both">شرکت شما به کدوم<br>بیشتر وابسته‌ست؟</div>
  <div class="a" style="font-size:42px;font-weight:800;margin-top:18px;animation:up .6s 2400ms both">💧 آب · ⚡ انرژی · 🌾 مواد خام</div>
  <div class="a" style="font-size:38px;font-weight:700;margin-top:10px;animation:up .6s 2700ms both">ریپلای کن 💬</div>
</div>
<div class="illw a" style="animation:up .8s 3000ms both"><img src="{img('q_group4_yellow')}" style="width:430px"></div>
{FOOT}</body>""")
for k,(s,h) in S.items(): (D/f's{k}.html').write_text(h); (D/f's{k}.sec').write_text(str(s))
