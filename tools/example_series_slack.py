import pathlib, sys, importlib.util as iu
sys.path.insert(0,'/home/claude/stories/v')
_sp=iu.spec_from_file_location('c2b','/home/claude/stories/crypto2/b.py'); base=iu.module_from_spec(_sp); _sp.loader.exec_module(base)
D=pathlib.Path(__file__).parent; C=base.C+"""<style>
.wood{background:linear-gradient(170deg,#4a2f1f 0%,#2c1b12 60%,#170e09 100%);color:#FFF4E6}
.wb{background:linear-gradient(180deg,#FDFDFB 0%,#ECEAE4 100%);color:#1c1c1c}
.chalk{background:radial-gradient(1000px 800px at 50% 30%,#2f4a3a 0%,#1c2e24 60%,#111c16 100%);color:#F3F7F0}
.sky{background:linear-gradient(170deg,#1f6fb2 0%,#13497a 60%,#0b2b48 100%);color:#fff}
.think{font-size:34px;color:#FFC94A;font-weight:800;margin-top:10px;margin-right:110px}
.marker{font-weight:900;color:#d7263d}
</style>"""
N=5
def prog(k,c): return '<div class="prog">'+''.join(f'<i style="{"background:"+c if i<=k else ""}"></i>' for i in range(1,N+1))+'</div>'
FOOT=base.FOOT
S={}
S[1]=(11,f"""<body class="wood">{C}{prog(1,'#FFC94A')}
<div class="pad" style="top:340px">
  <div class="a" style="font-size:36px;color:#e8cfb0;font-weight:700;animation:up .5s 100ms both">🗓️ جلسه‌ی بودجه‌ی سال بعد</div>
  <div class="a" style="display:flex;gap:20px;align-items:flex-end;margin-top:50px;animation:inR .6s 500ms both"><div style="font-size:90px">👨‍💼</div><div class="bub r">مدیر فروش: فروش سال بعد؟<br>حداکثر ۱۰۰ میلیارد!</div></div>
  <div class="a think" style="animation:up .5s 1600ms both">💭 (توی دلش: ۱۴۰ 😏)</div>
  <div class="a" style="display:flex;gap:20px;align-items:flex-end;margin-top:44px;animation:inR .6s 2600ms both"><div style="font-size:90px">👷</div><div class="bub r">مدیر تولید: هزینه‌ها؟<br>کمتر از ۸۰ نمیشه!</div></div>
  <div class="a think" style="animation:up .5s 3700ms both">💭 (توی دلش: ۶۵ 🤫)</div>
  <div class="a h" style="font-size:50px;margin-top:50px;text-align:center;animation:up .7s 4600ms both">این بازی اسم داره! 👉</div>
</div>{FOOT}</body>""")
S[2]=(8,f"""<body class="sky">{C}{prog(2,'#fff')}
<div class="pad" style="top:380px">
  <div class="a chip" style="animation:pop .6s 100ms both;background:#fff;color:#13497a">🎯 اول تو حدس بزن</div>
  <div class="a h" style="font-size:62px;margin-top:40px;line-height:1.35;animation:up .8s 400ms both">کم گفتن فروش و زیاد گفتن<br>هزینه، اسمش چیه؟</div>
  <div style="margin-top:56px;display:flex;flex-direction:column;gap:24px">
    <div class="a opt" style="animation:inR .5s 1100ms both">🛡️ بودجه‌ریزی محافظه‌کارانه</div>
    <div class="a opt" style="animation:inR .5s 1400ms both">🎈 ذخیره‌ی پنهان بودجه</div>
    <div class="a opt" style="animation:inR .5s 1700ms both">😅 زرنگی!</div>
  </div>
  <div class="a h" style="font-size:40px;margin-top:50px;text-align:center;animation:up .6s 2400ms both, pulse 1.6s 3s infinite">جواب در استوری بعدی 👀</div>
</div>{FOOT}</body>""")
S[3]=(11,f"""<body class="wb">{C}<div class="badge a" style="animation:pop .5s 100ms both;color:#1E7A78;background:rgba(30,122,120,.1)">📗 مفهوم پایه · تعریف CIMA</div>{prog(3,'#d7263d')}
<div class="pad" style="top:390px">
  <div class="a h" style="font-size:64px;animation:up .8s 300ms both">جواب: 🎈 <span class="marker">Budget Slack</span></div>
  <div class="a p" style="font-size:38px;margin-top:26px;line-height:1.7;animation:up .7s 900ms both">یعنی <b>عمداً</b> درآمد رو کمتر<br>و هزینه رو بیشتر از واقع بودجه کنی.</div>
  <div class="a box" style="margin-top:44px;background:#1c1c1c;color:#fff;animation:pop .7s 1900ms both">
    <div style="font-size:38px;font-weight:900;color:#FFC94A">چرا این کار رو می‌کنن؟</div>
    <div class="p" style="font-size:34px;margin-top:12px">رایج‌ترین دلیل: <b>پاداش</b> به «شکستن بودجه» گره خورده. بودجه‌ی آسون‌تر = پاداش راحت‌تر 💰</div>
  </div>
  <div class="a p" style="font-size:30px;margin-top:28px;opacity:.75;animation:up .6s 2900ms both">ریشه‌اش؟ مدیر اطلاعاتی داره که بالادستی نداره (عدم تقارن اطلاعاتی).</div>
</div>{FOOT}</body>""")
S[4]=(12,f"""<body class="chalk">{C}<div class="badge a" style="animation:pop .5s 100ms both;color:#FFC94A;background:rgba(255,201,74,.1)">✏️ مثال فرضی + پژوهش‌های دانشگاهی</div>{prog(4,'#FFC94A')}
<div class="pad" style="top:380px">
  <div class="a h" style="font-size:58px;line-height:1.35;animation:up .8s 300ms both">«زرنگی» گرون تموم میشه 💸</div>
  <div class="a box" style="margin-top:34px;background:rgba(255,255,255,.07);font-size:35px;line-height:1.75;animation:inR .6s 1000ms both">
    📦 تولید برای فروش ۱۰۰ برنامه‌ریزی کرد،<br>تقاضای واقعی ۱۴۰ بود ← <b style="color:#ff8a8a">۴۰ میلیارد فروش از دست رفت</b><br>
    🏦 ۱۵ میلیارد بودجه‌ی اضافه، بی‌استفاده موند
  </div>
  <div class="a" style="font-size:40px;font-weight:900;margin-top:40px;color:#FFC94A;animation:up .6s 2200ms both">🛠️ راه‌حل‌های حسابداری مدیریت:</div>
  <div class="a p" style="font-size:38px;margin-top:18px;line-height:1.9;animation:up .7s 2800ms both">
    🎯 پاداش بر اساس عملکرد واقعی<br>
    🔄 پیش‌بینی غلتان به‌جای بودجه‌ی سالانه‌ی ثابت<br>
    🤝 فرهنگ انصاف؛ پژوهش‌ها می‌گن پنهان‌کاری رو کم می‌کنه
  </div>
</div>{FOOT}</body>""")
S[5]=(10,f"""<body style="background:#0a0a0a;color:#fff">{C}<div class="badge a" style="animation:pop .5s 100ms both;color:#FFC94A;background:rgba(255,201,74,.1)">💬 دیدگاه کارشناسی</div>{prog(5,'#fff')}
<div class="pad" style="top:500px;text-align:center">
  <div class="a" style="font-size:40px;font-weight:800;color:#FFC94A;animation:up .5s 100ms both">📌 یادت بمونه</div>
  <div class="a h" style="font-size:64px;line-height:1.5;margin-top:36px;animation:up .8s 400ms both">بودجه‌ای که همیشه<br>«شکست» می‌خوره،<br>احتمالاً <span style="color:#ff5a5f">بودجه‌ی خوبی نیست</span> 🎈</div>
  <div class="a h" style="font-size:46px;line-height:1.5;margin-top:80px;animation:up .8s 2000ms both">تو شرکت شما بودجه رو «چاق» می‌کنن؟ 😏</div>
  <div class="a" style="font-size:42px;font-weight:800;margin-top:26px;animation:up .7s 2700ms both">🎈 همیشه  ·  🤏 یه کم  ·  😇 هرگز</div>
  <div class="a h" style="font-size:38px;margin-top:40px;animation:up .6s 3300ms both, pulse 1.6s 4s infinite">ریپلای کن 💬</div>
</div>{FOOT}</body>""")
for k,(s,h) in S.items(): (D/f's{k}.html').write_text(h); (D/f's{k}.sec').write_text(str(s))
