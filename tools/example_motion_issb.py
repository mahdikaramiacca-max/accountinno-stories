import pathlib, importlib.util as iu
_sp=iu.spec_from_file_location('c2b','/home/claude/stories/crypto2/b.py'); base=iu.module_from_spec(_sp); _sp.loader.exec_module(base)
D=pathlib.Path(__file__).parent; P=pathlib.Path('/home/claude/accountinno-stories/photos/illustrations')
def img(n): return (P/f'{n}.png').resolve().as_uri()
C=base.C+"""<style>
.illw{position:absolute;left:0;right:0;bottom:230px;text-align:center}.illw img{display:inline-block}
@keyframes fly{0%{transform:translate(-900px,300px) rotate(-20deg)}25%{transform:translate(-500px,-60px) rotate(15deg)}50%{transform:translate(-200px,180px) rotate(-10deg)}75%{transform:translate(120px,-40px) rotate(12deg)}100%{transform:translate(0,0) rotate(0)}}
@keyframes buzz{0%,100%{transform:translate(0,0)}25%{transform:translate(4px,-3px)}50%{transform:translate(-3px,3px)}75%{transform:translate(3px,2px)}}
@keyframes print{from{clip-path:inset(0 0 100% 0)}to{clip-path:inset(0 0 0 0)}}
@keyframes stamp{0%{opacity:0;transform:scale(3) rotate(-25deg)}60%{opacity:1;transform:scale(.9) rotate(-12deg)}100%{opacity:1;transform:scale(1) rotate(-12deg)}}
@keyframes flipout{to{transform:rotateY(90deg);opacity:0}}
@keyframes flipin{from{transform:rotateY(-90deg);opacity:0}to{transform:rotateY(0);opacity:1}}
@keyframes strike2{from{width:0}to{width:100%}}
@keyframes tile{from{opacity:0;transform:translateY(60px) scale(.7)}to{opacity:1;transform:none}}
.rc{background:#fff;border-radius:18px;padding:34px 40px;box-shadow:0 18px 50px rgba(0,0,0,.12);font-size:38px;font-weight:700;position:relative}
.rc .row{display:flex;justify-content:space-between;padding:16px 0;border-bottom:3px dashed #e3e3e3}
.card{border-radius:30px;padding:44px 40px;font-size:46px;font-weight:800;line-height:1.5;text-align:center}
.t{display:inline-block;width:250px;height:250px;border-radius:40px;margin:0 12px;font-size:110px;line-height:180px;color:#fff;font-weight:900}
.t span{display:block;font-size:36px;line-height:20px}
</style>"""
N=4
def prog(k,c): return '<div class="prog">'+''.join(f'<i style="{"background:"+c if i<=k else "background:rgba(0,0,0,.12)"}"></i>' for i in range(1,N+1))+'</div>'
FOOT='<div class="foot a" style="animation:up .6s 300ms both;color:#555"><span>مهدی کرمی · <span class="ltr">@accountinno</span></span><span class="ltr">ISSB</span></div>'
S={}
# 1 — thought experiment: the bee strike
S[1]=(8,f"""<body style="background:#FFF7D6;color:#2b2200">{C}{prog(1,'#E0A100')}
<div class="pad" style="top:300px;text-align:center">
  <div class="a" style="font-size:40px;font-weight:800;color:#b07d00;animation:up .5s 100ms both">🧪 یه آزمایش ذهنی</div>
  <div class="a h" style="font-size:76px;line-height:1.35;margin-top:24px;animation:up .7s 400ms both">زنبورها<br><span style="background:#2b2200;color:#FFD23F;padding:0 22px;border-radius:16px">اعتصاب</span> کردن! ✋</div>
  <div style="height:230px;position:relative"><div style="position:absolute;left:50%;top:40px;margin-left:-80px;font-size:160px;animation:fly 1.6s 300ms both, buzz .25s 1.9s 20"><span>🐝</span></div></div>
  <div class="a h" style="font-size:56px;line-height:1.4;animation:up .6s 2200ms both">سود کدوم شرکت<br>اول می‌ریزه؟ 📉</div>
  <div class="a p" style="font-size:36px;margin-top:20px;animation:up .6s 3000ms both">ISSB دقیقاً برای همین یه پیش‌نویس داده 👉</div>
</div>
<div class="illw a" style="animation:up .8s 3300ms both"><img src="{img('q_two_pink')}" style="width:430px"></div>
{FOOT}</body>""")
# 2 — nature's invoice
S[2]=(8,f"""<body style="background:#E3F2E8;color:#0f2a14">{C}<div class="badge prop a" style="animation:pop .5s 100ms both;color:#b26a00;background:rgba(224,161,0,.14)">📝 پیش‌نویس · ISSB · ۲۲ اکتبر ۲۰۲۶</div>{prog(2,'#2E9E4F')}
<div class="pad" style="top:360px">
  <div class="a h" style="font-size:60px;text-align:center;animation:up .6s 200ms both">🧾 صورتحسابِ طبیعت</div>
  <div class="rc" style="margin-top:30px;animation:print 1.4s 600ms both">
    <div class="row"><span>💧 آب برای تولید</span><span style="color:#999">؟</span></div>
    <div class="row"><span>🚢 رودخونه برای حمل</span><span style="color:#999">؟</span></div>
    <div class="row" style="border:0"><span>🐝 گرده‌افشانی</span><span style="color:#999">؟</span></div>
  </div>
<div style="text-align:left"><div class="a" style="display:inline-block;margin:-34px 0 0 30px;position:relative;border:7px solid #D7263D;color:#D7263D;border-radius:18px;padding:6px 22px;font-size:46px;font-weight:900;background:rgba(255,255,255,.85);animation:stamp .5s 2300ms both">⚠️ ریسک مالی</div></div>
  <div class="a p" style="font-size:36px;margin-top:30px;text-align:center;animation:up .6s 3000ms both">طبیعت فاکتور نمی‌فرسته…<br>ولی <b>وابستگی</b> بهش باید توی گزارش بیاد.</div>
</div>
<div class="illw a" style="animation:up .8s 3400ms both"><img src="{img('q_two_men_blue')}" style="width:430px"></div>
{FOOT}</body>""")
# 3 — myth vs fact flip card
S[3]=(8,f"""<body style="background:#1d1240;color:#fff">{C}{prog(3,'#FFD23F')}
<div class="pad" style="top:380px;perspective:1600px">
  <div class="a" style="text-align:center;font-size:44px;font-weight:800;color:#FFD23F;animation:up .5s 100ms both">باور یا واقعیت؟ 🤔</div>
  <div style="position:relative;margin-top:40px;height:520px">
    <div class="a card" style="position:absolute;inset:0;background:#D7263D;animation:tile .5s 400ms both, flipout .35s 2600ms forwards">
      <div style="font-size:36px;opacity:.85">❌ باور رایج</div>
      <div style="margin-top:24px">«از فردا همه‌ی شرکت‌ها<br>مجبورن گزارشش کنن»</div>
    </div>
    <div class="a card" style="position:absolute;inset:0;background:#0a7d4f;animation:flipin .4s 2950ms both">
      <div style="font-size:36px;opacity:.85">✅ واقعیت</div>
      <div style="margin-top:20px;font-size:44px">این «بیانیه‌ی رویه»‌ست،<br>نه استاندارد!</div>
      <div style="font-size:32px;font-weight:600;margin-top:20px;line-height:1.6">برای ادعای انطباق با استانداردهای ISSB الزامی نیست. ISSB پرسیده شاید بعداً استاندارد بشه.</div>
    </div>
  </div>
</div>
{FOOT.replace('color:#555','color:#bbb')}</body>""")
# 4 — takeaway + this-or-that
S[4]=(8,f"""<body style="background:#F0EDFF;color:#1d1240">{C}<div class="badge ok a" style="animation:pop .5s 100ms both;color:#0a7d4f;background:rgba(10,125,79,.1)">✅ مصوب · IFRS S1 &nbsp;|&nbsp; 📝 مهلت نظر: ۱۹ فوریه ۲۰۲۷</div>{prog(4,'#6b4bd1')}
<div class="pad" style="top:370px;text-align:center">
  <div class="a" style="background:#FFE66D;color:#2b2200;transform:rotate(-2deg);border-radius:8px;padding:30px 34px;font-size:38px;font-weight:700;line-height:1.6;box-shadow:0 12px 30px rgba(0,0,0,.12);animation:pop .6s 200ms both">📌 IFRS S1 همین الان هم ریسک‌های <b>بااهمیتِ</b> طبیعت رو می‌خواد. پیش‌نویس جدید فقط می‌گه <b>چطوری</b>.</div>
  <div class="a h" style="font-size:52px;margin-top:50px;animation:up .6s 1300ms both">شرکت تو به کدوم<br>بیشتر وابسته‌ست؟</div>
  <div style="margin-top:36px">
    <div class="a t" style="background:#1C8FC4;animation:tile .45s 1900ms both">💧<span>آب</span></div><div class="a t" style="background:#E08A00;animation:tile .45s 2150ms both">⚡<span>انرژی</span></div><div class="a t" style="background:#2E9E4F;animation:tile .45s 2400ms both">🌾<span>مواد خام</span></div>
  </div>
  <div class="a" style="font-size:42px;font-weight:800;margin-top:40px;animation:pop .5s 3000ms both">ایموجیش رو ریپلای کن 💬</div>
</div>
{FOOT}</body>""")
for k,(s,h) in S.items(): (D/f'n{k}.html').write_text(h); (D/f'n{k}.sec').write_text(str(s))
