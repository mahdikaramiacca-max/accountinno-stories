import pathlib
src=pathlib.Path('/home/claude/stories/issb/build2.py').read_text()
head=src[:src.index('S={}')]
exec(head.replace("D=pathlib.Path(__file__).parent","D=pathlib.Path('/home/claude/stories/ias2')"))
N=4
def prog(k,c): return '<div class="prog">'+''.join(f'<i style="{"background:"+c if i<=k else "background:rgba(0,0,0,.12)"}"></i>' for i in range(1,N+1))+'</div>'
FOOT=FOOT.replace('<span class="ltr">ISSB</span>','<span class="ltr">IAS 2</span>')
C+="""<style>
@keyframes slam{0%{opacity:0;transform:scale(1.8)}70%{opacity:1;transform:scale(.95)}100%{opacity:1;transform:scale(1)}}
@keyframes snow{from{transform:translateY(-200px)}to{transform:translateY(1900px)}}
@keyframes shrink{from{height:var(--h0)}to{height:var(--h1)}}
@keyframes crown{0%{opacity:0;transform:translateY(-60px) rotate(-20deg)}100%{opacity:1;transform:none}}
.bar{position:absolute;bottom:0;width:200px;border-radius:20px 20px 0 0;display:flex;align-items:flex-start;justify-content:center;padding-top:14px;font-size:44px;font-weight:900;color:#fff;box-sizing:border-box}
.rc{background:#fff;border-radius:18px;padding:26px 34px;box-shadow:0 18px 50px rgba(0,0,0,.12);font-size:38px;font-weight:700}
.rc .row{display:flex;justify-content:space-between;padding:14px 0;border-bottom:3px dashed #e3e3e3}
</style>"""
fa=lambda n: str(n).translate(str.maketrans("0123456789","۰۱۲۳۴۵۶۷۸۹"))
snow=''.join(f'<div style="position:absolute;left:{(i*97)%1040}px;top:0;font-size:{30+(i*7)%30}px;opacity:.7;animation:snow {5+(i%4)}s {-(i*0.7)%5:.1f}s linear infinite">❄️</div>' for i in range(14))
S={}
S[1]=(8,f"""<body style="background:#0f2238;color:#fff">{C}<div class="badge ok a" style="animation:pop .4s 100ms both;color:#5be3a0;background:rgba(91,227,160,.12)">✅ مصوب · IAS 2</div>{prog(1,'#7cc7ff')}
<div style="position:absolute;inset:0;overflow:hidden">{snow}</div>
<div class="pad" style="top:380px;text-align:center">
  <div class="a" style="font-size:190px;line-height:1.1;animation:pop .35s 0ms both">🧥</div>
  <div class="a h" style="font-size:60px;line-height:1.45;margin-top:20px;animation:up .35s 150ms both">کاپشن‌ها نفروختن…<br><span style="color:#7cc7ff">زمستون تموم شد</span> ❄️👋</div>
  <div class="a" style="font-size:52px;font-weight:900;margin-top:46px;animation:slam .45s 1300ms both">انبارت هنوز همون‌قدر می‌ارزه؟ 🤔</div>
  <div class="a" style="font-size:36px;color:#aac;margin-top:26px;animation:up .4s 2200ms both">جواب IAS 2 یه قاعده‌ی ساده‌ست 👉</div>
</div>
{FOOT.replace('color:#555','color:#9ab')}</body>""")
S[2]=(8,f"""<body style="background:#F3F6FB;color:#13223a">{C}{prog(2,'#1C8FC4')}
<div class="pad" style="top:330px;text-align:center">
  <div class="a h" style="font-size:52px;line-height:1.4;animation:up .3s 0ms both">موجودی = <span style="background:#FFD23F;padding:0 14px;border-radius:10px">کمترِ</span> این دوتا 👇</div>
  <div style="position:relative;height:560px;margin-top:40px">
    <div class="bar a" style="right:180px;height:460px;background:#8a96ab;animation:up .35s 300ms both">۱۰۰</div>
    <div class="bar a" style="left:180px;height:370px;background:#1C8FC4;animation:up .35s 600ms both">۸۰</div>
    <div class="a" style="position:absolute;left:250px;bottom:385px;font-size:80px;animation:crown .4s 1200ms both">👑</div>
  </div>
  <div style="display:flex;justify-content:space-between;padding:0 150px;margin-top:14px;font-size:34px;font-weight:800;flex-direction:row-reverse">
    <span class="a" style="color:#1C8FC4;animation:up .3s 700ms both">خالص ارزش فروش</span><span class="a" style="color:#556;animation:up .3s 400ms both">بهای تمام‌شده</span>
  </div>
  <div class="a" style="background:#fff;border-radius:22px;padding:20px 26px;margin-top:34px;font-size:33px;font-weight:700;line-height:1.7;box-shadow:0 8px 24px rgba(0,0,0,.06);animation:up .4s 1700ms both">خالص ارزش فروش = قیمت فروش برآوردی<br>− هزینه‌ی تکمیل − هزینه‌ی لازم برای فروش</div>
</div>
{FOOT}</body>""")
S[3]=(8,f"""<body style="background:#FFF6E6;color:#2a1a05">{C}<div class="badge prop a" style="animation:pop .4s 100ms both;color:#b26a00;background:rgba(224,161,0,.14)">💡 مثال فرضی</div>{prog(3,'#E08A00')}
<div class="pad" style="top:360px">
  <div class="a h" style="font-size:54px;text-align:center;animation:up .3s 0ms both">🧾 حساب کاپشن‌ها</div>
  <div class="rc a" style="margin-top:28px;animation:up .4s 300ms both">
    <div class="row"><span>بهای تمام‌شده</span><span>{fa(100)}</span></div>
    <div class="row"><span>قیمت فروش در حراج</span><span>{fa(90)}</span></div>
    <div class="row"><span>− هزینه‌ی فروش</span><span>({fa(10)})</span></div>
    <div class="row" style="border:0;color:#1C8FC4;font-weight:900"><span>= خالص ارزش فروش</span><span>{fa(80)}</span></div>
  </div>
  <div class="a" style="text-align:center;margin-top:34px;animation:slam .45s 1500ms both"><span style="display:inline-block;border:7px solid #D7263D;color:#D7263D;border-radius:18px;padding:8px 26px;font-size:50px;font-weight:900;background:rgba(255,255,255,.85);transform:rotate(-6deg)">کاهش ارزش: {fa(20)} 📉</span></div>
  <div class="a" style="font-size:38px;font-weight:800;text-align:center;margin-top:30px;line-height:1.6;animation:up .4s 2200ms both">همین دوره میره توی هزینه.<br>نه سال بعد، نه وقت فروش!</div>
</div>
{FOOT}</body>""")
S[4]=(8,f"""<body style="background:#EEF9F1;color:#0f2a14">{C}<div class="badge ok a" style="animation:pop .4s 100ms both;color:#0a7d4f;background:rgba(10,125,79,.1)">✅ مصوب · IAS 2</div>{prog(4,'#2E9E4F')}
<div class="pad" style="top:340px;text-align:center">
  <div class="a h" style="font-size:52px;line-height:1.45;animation:up .3s 0ms both">زمستون بعد قیمت برگشت بالا؟ 📈</div>
  <div class="a" style="background:#2E9E4F;color:#fff;border-radius:26px;padding:24px 28px;margin-top:26px;font-size:40px;font-weight:800;line-height:1.6;animation:slam .45s 400ms both">✅ کاهش ارزش برگشت می‌خوره<br><span style="font-size:34px">ولی فقط تا سقف همون {fa(20)}؛<br>بیشتر از بهای تمام‌شده هرگز!</span></div>
  <div class="a h" style="font-size:42px;margin-top:40px;animation:up .35s 1300ms both">انبار شما کِی NRV رو چک می‌کنه؟</div>
  <div style="margin-top:22px">
    <div class="a t" style="background:#2E9E4F;width:230px;height:230px;animation:tile .3s 1600ms both">📅<span>هر ماه</span></div><div class="a t" style="background:#E08A00;width:230px;height:230px;animation:tile .3s 1800ms both">🗓️<span>آخر سال</span></div><div class="a t" style="background:#D7263D;width:230px;height:230px;animation:tile .3s 2000ms both">🙈<span>هیچ‌وقت</span></div>
  </div>
  <div class="a" style="font-size:38px;font-weight:800;margin-top:24px;animation:pop .4s 2400ms both">ایموجیش رو ریپلای کنید 💬</div>
</div>
{FOOT}</body>""")
for k,(s,h) in S.items(): (D/f'h{k}.html').write_text(h); (D/f'h{k}.sec').write_text(str(s))
print('ok')
