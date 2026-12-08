import pathlib
src=pathlib.Path('/home/claude/stories/issb/build2.py').read_text()
exec(src[:src.index('S={}')].replace("D=pathlib.Path(__file__).parent","D=pathlib.Path('/home/claude/stories/variance')"))
N=3
def prog(k,c): return '<div class="prog">'+''.join(f'<i style="{"background:"+c if i<=k else "background:rgba(0,0,0,.12)"}"></i>' for i in range(1,N+1))+'</div>'
C+="""<style>
@keyframes slam{0%{opacity:0;transform:scale(1.8)}70%{opacity:1;transform:scale(.95)}100%{opacity:1;transform:scale(1)}}
@keyframes grow{from{transform:scaleY(0)}to{transform:scaleY(1)}}
.card{background:#fff;border-radius:22px;padding:24px 30px;box-shadow:0 14px 40px rgba(0,0,0,.10)}
.lab{display:inline-block;font-size:26px;font-weight:700;padding:6px 18px;border-radius:30px}
.opt2{display:inline-block;background:#fff;border-radius:20px;padding:18px 26px;margin:10px;font-size:40px;font-weight:800;box-shadow:0 8px 24px rgba(0,0,0,.08)}
</style>"""
fa=lambda n: str(n).translate(str.maketrans("0123456789","۰۱۲۳۴۵۶۷۸۹"))

F=FOOT.replace('<span class="ltr">ISSB</span>','<span class="ltr">CMA · Variance</span>')
P='#0E7C66'; R='#D7263D'
S={}
S[1]=(8,f"""<body style="background:#FFF4F0;color:#2a1208">{C}<div class="badge prop a" style="animation:pop .3s 0ms both;color:#b26a00;background:rgba(224,161,0,.14)">💡 مثال فرضی</div>{prog(1,R)}
<div class="pad" style="top:370px;text-align:center">
  <div class="a h" style="font-size:66px;line-height:1.35;animation:slam .35s 0ms both">بودجه‌ی مواد <span style="color:{R}">{fa(30)}٪</span> ترکید! 💥</div>
  <div style="display:flex;justify-content:center;gap:40px;margin-top:34px">
    <div class="card a" style="width:380px;animation:pop .3s 0ms both"><div style="font-size:36px;font-weight:700">📋 بودجه</div><div style="font-size:100px;font-weight:900">{fa(100)}</div><div style="font-size:30px">میلیون تومن</div></div>
    <div class="card a" style="width:380px;animation:pop .3s 150ms both;border:5px solid {R}"><div style="font-size:36px;font-weight:700">🧾 واقعی</div><div style="font-size:100px;font-weight:900;color:{R}">{fa(130)}</div><div style="font-size:30px">میلیون تومن</div></div>
  </div>
  <div class="a" style="font-size:64px;font-weight:900;margin-top:44px;animation:slam .4s 900ms both">مقصر کیه؟ 🕵️‍♂️</div>
  <div style="margin-top:24px">
    <div class="opt2 a" style="animation:pop .3s 1500ms both">🅰️ قیمت مواد گرون شد</div><br>
    <div class="opt2 a" style="animation:pop .3s 1800ms both">🅱️ بیشتر مصرف کردیم</div>
  </div>
  <div class="a" style="display:inline-block;margin-top:40px;background:#fff;border-radius:16px;padding:10px 22px;font-size:28px;font-weight:700;color:#6b4bd1;box-shadow:0 6px 16px rgba(0,0,0,.06);animation:up .4s 3000ms both">✅ جواب کوییز دیروز: <b>{fa(3)} میلیون</b> (ماهی {fa(1)} میلیون × {fa(3)} ماه)</div>
</div>
{F}</body>""")
S[2]=(8,f"""<body style="background:#F3F6FB;color:#13223a">{C}<div class="badge a" style="animation:pop .4s 100ms both;color:#1C6FA4;background:rgba(28,143,196,.1)">📘 آموزشی · مثال فرضی</div>{prog(2,R)}
<div class="pad" style="top:320px">
  <div class="card a" style="font-size:34px;font-weight:700;line-height:1.8;animation:up .35s 0ms both">
    📋 بودجه: <b>{fa('1,000')}</b> کیلو × <b>{fa(100)}</b> هزار = {fa(100)} میلیون<br>
    🧾 واقعی: <b>{fa('1,040')}</b> کیلو × <b>{fa(125)}</b> هزار = {fa(130)} میلیون
  </div>
  <div class="card a" style="margin-top:22px;animation:inR .35s 900ms both"><div style="font-size:40px;font-weight:900;color:{R}">💰 انحراف قیمت: {fa(26)} میلیون</div><div style="font-size:30px;font-weight:600;color:#556;margin-top:6px">({fa(125)} − {fa(100)}) × {fa('1,040')} کیلو</div></div>
  <div class="card a" style="margin-top:18px;animation:inR .35s 1700ms both"><div style="font-size:40px;font-weight:900;color:#E08A00">📦 انحراف مقدار: {fa(4)} میلیون</div><div style="font-size:30px;font-weight:600;color:#556;margin-top:6px">({fa('1,040')} − {fa('1,000')}) کیلو × {fa(100)} هزار</div></div>
  <div class="a" style="text-align:center;margin-top:26px;font-size:46px;font-weight:900;animation:slam .4s 2700ms both">جواب: بیشترش 🅰️ قیمت!</div>
  <div class="a" style="text-align:center;margin-top:18px;font-size:36px;font-weight:800;animation:pop .4s 3800ms both">واحد خرید: 😅 &nbsp;&nbsp; واحد تولید: 😇</div>
</div>
{F}</body>""")
S[3]=(8,f"""<body style="background:#EEF9F5;color:#0c2a22">{C}<div class="badge a" style="animation:pop .4s 100ms both;color:{P};background:rgba(14,124,102,.12)">📌 اسکرین‌شات بگیر</div>{prog(3,P)}
<div class="pad" style="top:370px">
  <div class="card a" style="animation:up .35s 0ms both">
    <div style="font-size:42px;font-weight:900;text-align:center;margin-bottom:12px">تحلیل انحراف مواد 🧮</div>
    <div style="font-size:33px;font-weight:700;line-height:1.9">💰 <b>قیمت</b> = (قیمت واقعی − قیمت بودجه) × مقدار واقعی<br>📦 <b>مقدار</b> = (مقدار واقعی − مقدار بودجه) × قیمت بودجه</div>
    <div style="text-align:center;margin-top:14px"><span class="lab" style="background:#FFF3D6;color:#9a6a00;font-size:30px">💡 هر دو با هم = کل انحراف</span></div>
  </div>
  <div style="height:340px"></div>
  <div class="a" style="text-align:center;font-size:36px;font-weight:800;color:{P};animation:up .4s 1500ms both">کوییز: جواب بده 👆</div>
</div>
{F}</body>""")
for k,(s,h) in S.items(): (D/f'k{k}.html').write_text(h)
print('ok')
