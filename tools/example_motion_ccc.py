import pathlib
src=pathlib.Path('/home/claude/stories/issb/build2.py').read_text()
head=src[:src.index('S={}')]
exec(head.replace("D=pathlib.Path(__file__).parent","D=pathlib.Path('/home/claude/stories/ccc')"))
N=4
def prog(k,c): return '<div class="prog">'+''.join(f'<i style="{"background:"+c if i<=k else "background:rgba(0,0,0,.12)"}"></i>' for i in range(1,N+1))+'</div>'
FOOT=FOOT.replace('<span class="ltr">ISSB</span>','<span class="ltr">CCC · CMA</span>')
C+="""<style>
@keyframes slam{0%{opacity:0;transform:scale(1.8)}70%{opacity:1;transform:scale(.95)}100%{opacity:1;transform:scale(1)}}
@keyframes plane{0%{transform:translate(420px,60px) rotate(-8deg)}100%{transform:translate(-420px,-60px) rotate(-8deg)}}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-14px)}}
.rc{background:#fff;border-radius:18px;padding:26px 34px;box-shadow:0 18px 50px rgba(0,0,0,.12);font-size:38px;font-weight:700}
.rc .row{display:flex;justify-content:space-between;padding:14px 0;border-bottom:3px dashed #e3e3e3}
.stop{display:flex;align-items:center;gap:22px;background:#fff;border-radius:24px;padding:20px 26px;margin-top:20px;box-shadow:0 8px 24px rgba(0,0,0,.07);font-size:36px;font-weight:800;text-align:right}
.stop .e{font-size:66px}
.stop small{display:block;font-size:26px;font-weight:600;color:#667;margin-top:4px}
.op{font-size:64px;font-weight:900;margin-top:10px}
</style>"""
fa=lambda n: str(n).translate(str.maketrans("0123456789","۰۱۲۳۴۵۶۷۸۹"))
S={}
S[1]=(8,f"""<body style="background:#10233a;color:#fff">{C}<div class="badge a" style="animation:pop .4s 100ms both;color:#9fd3ff;background:rgba(124,199,255,.12)">📘 آموزشی · مدیریت مالی</div>{prog(1,'#7cc7ff')}
<div class="pad" style="top:360px;text-align:center">
  <div class="a" style="font-size:210px;font-weight:900;line-height:1;color:#FFD23F;animation:slam .4s 0ms both">{fa(75)} روز</div>
  <div class="a h" style="font-size:58px;line-height:1.45;margin-top:24px;animation:up .35s 250ms both">پولت کجاست؟ 💸</div>
  <div style="position:relative;height:200px;margin-top:20px"><div style="position:absolute;left:50%;top:40px;margin-left:-60px;font-size:120px;animation:plane 3.5s 900ms linear both">✈️💰</div></div>
  <div class="a" style="font-size:44px;font-weight:800;line-height:1.6;animation:up .4s 1800ms both">رفته مسافرت:<br><span style="color:#7cc7ff">انبار ← مشتری ← دوباره حسابت</span></div>
  <div class="a" style="font-size:36px;color:#aac;margin-top:30px;animation:up .4s 3000ms both">اسم این سفر: <b class="ltr" style="color:#fff">Cash Conversion Cycle</b> 👉</div>
</div>
{FOOT.replace('color:#555','color:#9ab')}</body>""")
S[2]=(8,f"""<body style="background:#F3F6FB;color:#13223a">{C}<div class="badge a" style="animation:pop .4s 100ms both;color:#1C6FA4;background:rgba(28,143,196,.1)">📘 آموزشی</div>{prog(2,'#1C8FC4')}
<div class="pad" style="top:300px;text-align:center">
  <div class="a h" style="font-size:50px;line-height:1.4;animation:up .3s 0ms both">چرخه‌ی تبدیل وجه نقد = 👇</div>
  <div class="stop a" style="animation:inR .35s 250ms both"><span class="e">📦</span><div>روزهای ماندن کالا در انبار<small class="ltr">DIO</small></div></div>
  <div class="op a" style="color:#2E9E4F;animation:pop .3s 550ms both">+</div>
  <div class="stop a" style="animation:inR .35s 700ms both"><span class="e">🧾</span><div>روزهای وصول از مشتری<small class="ltr">DSO</small></div></div>
  <div class="op a" style="color:#D7263D;animation:pop .3s 1000ms both">−</div>
  <div class="stop a" style="animation:inR .35s 1150ms both"><span class="e">🤝</span><div>روزهایی که به تأمین‌کننده بدهکاری<small class="ltr">DPO</small></div></div>
  <div class="a" style="background:#FFD23F;color:#2b2200;border-radius:18px;padding:18px 24px;margin-top:34px;font-size:34px;font-weight:800;line-height:1.6;transform:rotate(-1.5deg);animation:pop .4s 2000ms both">تنها جایی که «دیر پول دادن» امتیاز داره 😅<br><span style="font-size:28px;font-weight:600">(تا وقتی تأمین‌کننده قهر نکرده!)</span></div>
</div>
{FOOT}</body>""")
S[3]=(8,f"""<body style="background:#FFF6E6;color:#2a1a05">{C}<div class="badge prop a" style="animation:pop .4s 100ms both;color:#b26a00;background:rgba(224,161,0,.14)">💡 مثال فرضی</div>{prog(3,'#E08A00')}
<div class="pad" style="top:340px">
  <div class="a h" style="font-size:52px;text-align:center;animation:up .3s 0ms both">🏭 یه کارخونه‌ی شیرینی</div>
  <div class="rc a" style="margin-top:28px;animation:up .4s 300ms both">
    <div class="row"><span>📦 کالا توی انبار</span><span>{fa(60)} روز</span></div>
    <div class="row"><span>🧾 + وصول از مشتری</span><span>{fa(45)} روز</span></div>
    <div class="row"><span>🤝 − پرداخت به تأمین‌کننده</span><span>({fa(30)}) روز</span></div>
    <div class="row" style="border:0;color:#D7263D;font-weight:900"><span>= پولِ قفل‌شده</span><span>{fa(75)} روز</span></div>
  </div>
  <div class="a" style="text-align:center;margin-top:34px;animation:slam .45s 1500ms both"><span style="display:inline-block;border:7px solid #D7263D;color:#D7263D;border-radius:18px;padding:8px 26px;font-size:46px;font-weight:900;background:rgba(255,255,255,.85);transform:rotate(-5deg)">{fa(75)} روز سرمایه در گردش لازمه 🔒</span></div>
  <div class="a" style="font-size:36px;font-weight:800;text-align:center;margin-top:30px;line-height:1.6;animation:up .4s 2300ms both">هر روز کمتر = نقدینگی بیشتر،<br>بدون حتی یه ریال وام 🙌</div>
</div>
{FOOT}</body>""")
S[4]=(8,f"""<body style="background:#EEF9F1;color:#0f2a14">{C}<div class="badge prop a" style="animation:pop .4s 100ms both;color:#b26a00;background:rgba(224,161,0,.14)">💡 مثال فرضی · کوییز</div>{prog(4,'#2E9E4F')}
<div class="pad" style="top:330px;text-align:center">
  <div class="a h" style="font-size:50px;line-height:1.45;animation:up .3s 0ms both">🛒 یه سوپرمارکت:</div>
  <div class="a" style="background:#fff;border-radius:24px;padding:20px 26px;margin-top:20px;font-size:36px;font-weight:800;line-height:1.8;box-shadow:0 8px 24px rgba(0,0,0,.06);animation:up .35s 300ms both">📦 کالا {fa(15)} روز توی قفسه<br>🧾 مشتری نقد می‌خره ({fa(0)} روز)<br>🤝 به پخش‌کننده {fa(40)} روز بعد پول می‌ده</div>
  <div class="a h" style="font-size:46px;margin-top:34px;animation:slam .4s 1200ms both">CCC چند روزه؟ 🤔</div>
  <div style="margin-top:20px">
    <div class="a t" style="background:#1C8FC4;width:230px;height:230px;animation:tile .3s 1600ms both">🍎<span>{fa(55)}</span></div><div class="a t" style="background:#E08A00;width:230px;height:230px;animation:tile .3s 1800ms both">🍌<span>{fa(25)}</span></div><div class="a t" style="background:#6b4bd1;width:230px;height:230px;animation:tile .3s 2000ms both">🍇<span class="ltr">−{fa(25)}</span></div>
  </div>
  <div class="a" style="font-size:38px;font-weight:800;margin-top:24px;animation:pop .4s 2400ms both">میوه‌ی جوابت رو ریپلای کن 💬<br><span style="font-size:32px;color:#2E7D4F">جواب درست فردا 👀</span></div>
</div>
{FOOT}</body>""")
for k,(s,h) in S.items(): (D/f'c{k}.html').write_text(h); (D/f'c{k}.sec').write_text(str(s))
print('ok')
