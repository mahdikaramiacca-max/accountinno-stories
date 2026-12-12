import json, re, pathlib, sys
sys.path.insert(0,'/home/claude/stories'); from vrender import BASE_CSS
D=pathlib.Path('/home/claude/stories/dws'); A='file:///home/claude/stories/assets3d/'
TM=json.load(open(D/'voice/times.json')); T=round(TM[-1][1]+2.3,2)
ms=lambda s:f'{int(s*1000)}ms'
def win(s,e): return f'animation:off .2s {ms(e)} forwards' if s<=0 else f'opacity:0;animation:on .01s {ms(s)} both, off .2s {ms(e)} forwards'
def an(k,d,dur=.45): return f'animation:{k} {dur}s {ms(d)} cubic-bezier(.2,.9,.25,1.05) both'
css=BASE_CSS+'''
body{margin:0;width:1080px;height:1920px;overflow:hidden;background:transparent;font-family:V;direction:rtl}
.sc{position:absolute;inset:0}
.dark{position:absolute;inset:0;background:radial-gradient(circle at 50% 40%,#123a2a 0%,#06140e 60%,#020604 100%)}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.55),rgba(0,0,0,.25) 35%,rgba(0,0,0,.35) 60%,rgba(0,0,0,.75))}
.t{position:absolute;left:60px;right:150px;text-align:center;color:#fff;font-weight:900;text-shadow:0 4px 18px rgba(0,0,0,.6)}
.g{color:#3CE08A}.r{color:#FF5A5F}.y{color:#FFD21F}
.chip{display:inline-block;background:#FFD21F;color:#141414;padding:4px 30px 14px;border-radius:20px;text-shadow:none;box-shadow:0 18px 36px rgba(0,0,0,.45)}
.chip.k{background:#141414;color:#fff}.chip.w{background:#fff;color:#141414}.chip.gr{background:#1E9E62;color:#fff}
.stamp{display:inline-block;border:8px solid #FF5A5F;color:#FF5A5F;border-radius:14px;padding:4px 26px 12px;background:rgba(0,0,0,.55);transform:rotate(-6deg)}
.card{position:absolute;left:80px;right:170px;border-radius:28px;background:rgba(10,20,15,.72);border:4px solid rgba(255,255,255,.3);padding:26px;color:#fff;text-align:center;backdrop-filter:blur(6px)}
@keyframes on{from{opacity:0}to{opacity:1}}@keyframes off{from{opacity:1}to{opacity:0}}
@keyframes slam{0%{opacity:0;transform:scale(2.3)}60%{opacity:1;transform:scale(.93)}100%{opacity:1;transform:scale(1)}}
@keyframes up{from{opacity:0;transform:translateY(60px)}to{opacity:1;transform:none}}
@keyframes stampIn{0%{opacity:0;transform:scale(2.2) rotate(-14deg)}70%{opacity:1;transform:scale(.94) rotate(-6deg)}100%{opacity:1;transform:rotate(-6deg)}}
@keyframes strike{from{width:0}to{width:110%}}
@keyframes zin{from{opacity:0;transform:scale(.7)}to{opacity:1;transform:none}}
@keyframes flash{0%{opacity:0}30%{opacity:.8}100%{opacity:0}}
@keyframes floaty{0%,100%{transform:translateY(0) rotate(-4deg)}50%{transform:translateY(-18px) rotate(3deg)}}
.ltr{direction:ltr;unicode-bidi:isolate;display:inline-block}
'''
L=[tuple(x) for x in TM]; S=[]
def scene(s,e,body,bg='shade'): S.append(f'<div class="sc" style="{win(s,e)}"><div class="{bg}"></div>{body}</div>')
# 1 hook — visible frame 0
a,b=L[0]; e=L[1][0]
scene(0,e,f'''
<div class="t" style="top:360px;font-size:46px;color:#bfe9d2">مدیر پایداری‌شون گفت:</div>
<div class="t" style="top:440px;font-size:92px">«عدد گزارش <span class="g">سبز</span><br>دروغه» 🌿</div>
<div class="t" style="top:760px;font-size:70px;{an('slam',2.0)}"><span class="stamp">اخراجش کردن</span></div>
<div class="t" style="top:960px;font-size:62px;{an('up',3.6)}">یک سال بعد…</div>
<div class="t" style="top:1080px;font-size:86px;{an('slam',4.6)}">🚔 <span class="r">پلیس اومد</span></div>
<div style="position:absolute;inset:0;background:#c0182a;opacity:0;animation:flash .5s {ms(4.6)} both"></div>''','dark')
# 2 DWS + 459bn (city)
a,b=L[1]
scene(a,L[2][0],f'''
<div class="t" style="top:300px;font-size:46px;{an('up',a)}">فرانکفورت 🇩🇪</div>
<div class="t" style="top:390px;font-size:50px;{an('slam',a+.8)}"><span class="chip w" style="font-size:50px">DWS · بازوی سرمایه‌گذاری دویچه‌بانک</span></div>
<div class="t" style="top:580px;font-size:40px;color:#ddd;{an('up',a+3.2)}">گزارش سالانه‌ی ۲۰۲۰:</div>
<div class="t" style="top:650px;font-size:170px;direction:ltr;{an('up',a+4.2)}">€<span data-from="0" data-to="459" data-start="{int((a+4.4)*1000)}" data-dur="1800"></span><span style="font-size:70px"> میلیارد</span></div>
<div class="t" style="top:900px;font-size:56px;{an('slam',a+7.2)}"><span class="chip gr">با معیارهای پایداری 🌱</span></div>''')
# 3 meaning (green)
a,b=L[2]
scene(a,L[3][0],f'''<div class="t" style="top:560px;font-size:64px;line-height:1.5;{an('slam',a+.1)}">یعنی:<br><span class="chip">«پولت جای سبز و مسئولانه‌ست» 🌿</span></div>''')
# 4 Fixler (office)
a,b=L[3]
scene(a,L[4][0],f'''
<div class="t" style="top:330px;font-size:44px;{an('up',a)}">ولی مدیر پایداری خودِ شرکت…</div>
<div class="t" style="top:420px;font-size:72px;{an('slam',a+1.2)}">دزیره فیکسلر 👩‍💼</div>
<div class="t" style="top:600px;font-size:60px;{an('slam',a+2.8)}"><span class="chip">ادعا ≫ واقعیت</span></div>''')
# 5 fired, went public (office)
a,b=L[4]
scene(a,L[5][0],f'''
<div class="t" style="top:380px;font-size:72px;{an('stampIn',a+.2,.5)}"><span class="stamp">اخراج · مارس ۲۰۲۱</span></div>
<div class="t" style="top:600px;font-size:62px;{an('up',a+2.0)}">چند ماه بعد:</div>
<div class="t" style="top:700px;font-size:80px;{an('slam',a+2.6)}">📢 علنیش کرد</div>''')
# 6 raid (police)
a,b=L[5]
scene(a,L[6][0],f'''
<div class="t" style="top:340px;font-size:60px;{an('up',a)}">مه ۲۰۲۲</div>
<div class="t" style="top:440px;font-size:76px;{an('slam',a+.8)}">🚔 بازرسی پلیس</div>
<div class="t" style="top:560px;font-size:40px;color:#ddd;{an('up',a+1.6)}">دفترهای DWS و دویچه‌بانک</div>
<div class="t" style="top:720px;font-size:60px;{an('slam',a+3.4)}"><span class="chip">فرداش: استعفای مدیرعامل</span></div>''')
# 7 fines (dark)
a,b=L[6]
scene(a,L[7][0],f'''
<div class="t" style="top:320px;font-size:48px;color:#bfe9d2;{an('up',a)}">جریمه‌ها 💸</div>
<div class="card" style="top:420px;{an('slam',a+.5)}"><div style="font-size:36px;font-weight:800">کمیسیون بورس آمریکا (SEC)</div><div style="font-size:120px;font-weight:900;direction:ltr" class="r">$<span data-from="0" data-to="19" data-start="{int((a+.8)*1000)}" data-dur="1200"></span>M</div><div style="font-size:30px;color:#ffd">بزرگ‌ترین جریمه‌ی سبزشویی تا اون روز</div></div>
<div class="card" style="top:800px;{an('slam',a+4.4)}"><div style="font-size:36px;font-weight:800">دادستانی فرانکفورت</div><div style="font-size:120px;font-weight:900;direction:ltr" class="r">€<span data-from="0" data-to="25" data-start="{int((a+4.7)*1000)}" data-dur="1200"></span>M</div></div>''','dark')
# 8 company position (city again)
a,b=L[7]
scene(a,L[8][0],f'''
<div class="t" style="top:340px;font-size:52px;{an('up',a)}">موضع خود شرکت 🏢</div>
<div class="card" style="top:450px;font-size:44px;font-weight:800;line-height:1.7;{an('slam',a+.6)}">«اشتباهی توی صورت‌های مالی<br>پیدا نشده»</div>
<div class="t" style="top:780px;font-size:48px;{an('slam',a+3.0)}"><span class="chip">جریمه از قبل ذخیره شده بود ✓</span></div>''')
# 9 lesson (wind)
a,b=L[8]
scene(a,L[9][0],f'''
<div class="t" style="top:330px;font-size:70px;{an('slam',a)}">📌 درس</div>
<div class="t" style="top:470px;font-size:62px;line-height:1.5;{an('up',a+.8)}">ادعای «سبز» هم<br><span class="chip">سند می‌خواد</span></div>
<div class="t" style="top:780px;font-size:44px;line-height:1.6;{an('up',a+3.6)}">استانداردهای جدید پایداری<br><span class="ltr" style="color:#bfe9d2">(ISSB · IFRS S1 / S2)</span></div>''')
# 10 free word vs fines (dark)
a,b=L[9]
scene(a,L[10][0],f'''
<div class="t" style="top:420px;font-size:150px"><span style="position:relative;display:inline-block" class="g">«سبز»<span style="position:absolute;right:-5%;top:52%;height:18px;background:#FF5A5F;border-radius:9px;animation:strike .4s {ms(a+1.8)} both"></span></span></div>
<div class="t" style="top:700px;font-size:56px;{an('up',a+.4)}">مجانی بود 🆓</div>
<div class="t" style="top:820px;font-size:60px;{an('slam',a+2.2)}"><span class="chip">پاک کردنش: ۲ جریمه‌ی میلیونی 💸</span></div>''','dark')
# 11 CTA (dark)
a,b=L[10]
scene(a,b+.25,f'''
<div class="t" style="top:440px;font-size:66px;line-height:1.5;{an('slam',a)}">شرکت شما هم<br>ادعای سبز داره؟ 🤔</div>
<div class="t" style="top:740px;font-size:80px;{an('slam',a+1.6)}">بنویس: <span class="chip gr">آره</span> / <span class="chip w">نه</span></div>''','dark')
# outro
s=b+.25
S.append(f'''<div class="sc" style="{win(s,T+1)}"><div style="position:absolute;inset:0;background:#141414"></div>
<div style="position:absolute;top:820px;left:0;right:0;text-align:center"><span style="display:inline-block;border:5px solid #fff;padding:10px 40px;font-size:76px;font-weight:900;color:#fff;letter-spacing:2px;animation:zin .35s {ms(s)} both" class="ltr">ACCOUNTINNO</span></div>
<div style="position:absolute;top:990px;left:0;right:0;text-align:center;font-size:40px;font-weight:700;color:#ddd;animation:up .3s {ms(s+.3)} both">پرونده‌های پایداری · قسمت ۱</div></div>''')
# subtitles
SUB=["مدیر پایداری‌شون گفت عدد گزارش سالانه دروغه. اخراجش کردن. یک سال بعد… پلیس اومد.",
"فرانکفورت. شرکت مدیریت سرمایه‌ی دویچه‌بانک (DWS)، توی گزارش سالانه‌ی ۲۰۲۰ می‌گه ۴۵۹ میلیارد یورو از دارایی‌هاش با معیارهای پایداری (ESG) مدیریت می‌شه.",
"یعنی: پولت رو جای مسئولانه و سبز سرمایه‌گذاری می‌کنیم.",
"ولی مدیر پایداری خودِ شرکت، دزیره فیکسلر، می‌گه این ادعا خیلی بزرگ‌تر از واقعیته.",
"مارس ۲۰۲۱ اخراج می‌شه. چند ماه بعد، ماجرا رو علنی می‌کنه.",
"مه ۲۰۲۲. پلیس به دفترهای DWS و دویچه‌بانک می‌ریزه. فرداش مدیرعامل استعفا می‌ده.",
"کمیسیون بورس آمریکا (SEC) ۱۹ میلیون دلار جریمه‌اش می‌کنه؛ بزرگ‌ترین جریمه‌ی سبزشویی تا اون روز. دادستانی فرانکفورت هم ۲۵ میلیون یورو.",
"خود شرکت می‌گه توی صورت‌های مالیش اشتباهی پیدا نشده، و برای جریمه از قبل ذخیره (IAS 37) گرفته بود.",
"درس: ادعای سبز هم مثل هر عدد مالی، سند می‌خواد. استانداردهای جدید پایداری (ISSB) هم دقیقاً برای همین اومدن.",
"کلمه‌ی سبز مجانی بود. پاک کردنش، دو تا جریمه‌ی میلیونی خرج داشت.",
"تو شرکت شما هم ادعای سبز دارن؟ فقط بنویس: آره یا نه."]
for (a,b),txt in zip(L,SUB):
    txt=re.sub(r'\(([A-Z][A-Za-z0-9 ]*)\)',lambda m:'<span class="ltr">('+m.group(1)+')</span>',txt)
    toks0=re.findall(r'<span class="ltr">[^<]*</span>|\S+',txt); toks=[]
    for w in toks0:
        if toks and re.fullmatch(r'[.،؛:؟…]+',w): toks[-1]+=w
        else: toks.append(w)
    chunks=[];cur=[]
    for w in toks:
        cur.append(w)
        if len(cur)>=5 or (w.endswith(('.','؛','،',':','؟','…')) and len(cur)>=2): chunks.append(' '.join(cur)); cur=[]
    if cur: chunks.append(' '.join(cur))
    wl=[len(re.sub('<[^>]+>','',c)) for c in chunks]; tot=sum(wl); t=a
    for c,n in zip(chunks,wl):
        d=(b-a)*n/tot; S.append(f'<div style="position:absolute;left:60px;right:150px;top:1360px;text-align:center;{win(t,t+d)};animation-duration:.01s,.01s"><span style="display:inline-block;background:rgba(10,10,10,.82);color:#fff;font-size:44px;font-weight:800;padding:10px 26px;border-radius:14px;line-height:1.5">{c}</span></div>'); t+=d
src='<div style="position:absolute;top:240px;left:70px;font-size:24px;font-weight:700;color:rgba(255,255,255,.75);z-index:9;text-shadow:0 1px 3px #000">@accountinno · پرونده‌ی واقعی · منابع: SEC، دادستانی فرانکفورت، Bloomberg</div>'
(D/'reel.html').write_text(f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{''.join(S)}{src}</body></html>")
json.dump({'T':T,'L':L},open(D/'scenes.json','w')); print('ok',T)
