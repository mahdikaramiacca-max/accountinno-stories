import pathlib, json, re
exec(open('/home/claude/stories/reel20c/head.py').read().replace("reel20c'","issa'").replace('T=56.0','T=58.5'))
TM=json.load(open('/home/claude/stories/issa/voice/times.json'))
INK='#141414'; PAPER='#F4EFE4'; RED='#E5383B'; GRN='#1E9E62'
css=css.replace(f"background:{NV};font-family:V","background:transparent;font-family:V")
css+="""
.grid{position:absolute;inset:0;background-color:#F4EFE4;background-image:linear-gradient(#cfdbe3 2px,transparent 2px),linear-gradient(90deg,#cfdbe3 2px,transparent 2px);background-size:60px 60px}
.grid:after{content:'';position:absolute;inset:0;background:radial-gradient(circle at 50% 45%,transparent 55%,rgba(60,40,10,.18))}
.paper{box-sizing:border-box;position:absolute;background:#fff;box-shadow:0 22px 40px rgba(0,0,0,.28),0 2px 0 rgba(0,0,0,.05);padding:34px 40px;color:#141414}
.tape{position:absolute;width:170px;height:54px;background:rgba(255,226,120,.78);box-shadow:0 2px 4px rgba(0,0,0,.1)}
.strip{display:inline-block;background:#fff;color:#141414;font-weight:900;padding:6px 26px 14px;box-shadow:0 14px 26px rgba(0,0,0,.35)}
.strip.k{background:#141414;color:#fff}
.strip.y{background:#FFD21F}
.out{color:transparent;-webkit-text-stroke:4px #141414}
.bc{height:90px;width:300px;background:repeating-linear-gradient(90deg,#141414 0 4px,transparent 4px 7px,#141414 7px 9px,transparent 9px 14px,#141414 14px 20px,transparent 20px 23px)}
.stamp{display:inline-block;border:8px solid #E5383B;color:#E5383B;border-radius:14px;padding:6px 26px;font-weight:900;background:rgba(255,255,255,.85)}
@keyframes drop{0%{opacity:0;transform:translateY(-140px) rotate(var(--r,0deg)) scale(1.15)}60%{opacity:1}100%{opacity:1;transform:rotate(var(--r,0deg))}}
@keyframes slideIn{0%{opacity:0;transform:translateX(320px) rotate(var(--r,0deg))}100%{opacity:1;transform:rotate(var(--r,0deg))}}
@keyframes slideInL{0%{opacity:0;transform:translateX(-320px) rotate(var(--r,0deg))}100%{opacity:1;transform:rotate(var(--r,0deg))}}
@keyframes stampIn{0%{opacity:0;transform:scale(2.2) rotate(-14deg)}70%{opacity:1;transform:scale(.94) rotate(-7deg)}100%{opacity:1;transform:scale(1) rotate(-7deg)}}
@keyframes rip{0%{transform:rotate(-3deg)}100%{transform:translate(-700px,260px) rotate(-35deg);opacity:0}}
@keyframes cross{from{width:0}to{width:108%}}
@keyframes par{from{transform:translateY(0)}to{transform:translateY(-40px)}}
@keyframes parS{from{transform:scale(1)}to{transform:scale(1.06)}}
"""
fa=lambda s: str(s).translate(str.maketrans("0123456789","۰۱۲۳۴۵۶۷۸۹"))
L=[tuple(x) for x in TM]
B=[0.0]+[round((L[i][1]+L[i+1][0])/2,2) for i in range(8)]+[T]   # scene i: B[i]..B[i+1]
def an(name,d,dur=.45,ease='cubic-bezier(.2,.9,.25,1.05)'): return f'animation:{name} {dur}s {ms(d)} {ease} both'
shade='<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35),rgba(0,0,0,.05) 40%,rgba(0,0,0,.45))"></div>'
def grid(s,e): return f'<div class="grid" style="animation:parS {e-s:.2f}s {ms(s)} linear both"></div>'
# ---- 1 hook (solar clip)
s,e=B[0],B[1]
add(s,e,f'''{shade}
<div style="position:absolute;top:250px;left:0;right:0;text-align:center"><span class="strip k" style="font-size:66px;--r:-2deg;{an('slideIn',s+.15)}">گزارش پایداری 🌱</span></div>
<div style="position:absolute;top:400px;left:0;right:0;text-align:center"><span class="strip" style="font-size:58px;--r:1.5deg;{an('slideInL',s+1.6)}">استاندارد رسیدگی</span></div>
<div style="position:absolute;top:530px;left:0;right:0;text-align:center"><span class="strip y" style="font-size:58px;--r:-1deg;{an('slideIn',s+2.4)}">مخصوص خودش رو داره</span></div>
<div style="position:absolute;top:760px;left:140px;right:140px;--r:-3deg;{an('drop',s+4.4,.55)}" class="paper">
  <div class="tape" style="top:-26px;right:60px;transform:rotate(6deg)"></div>
  <div style="font-size:150px;font-weight:900;line-height:1;text-align:center" class="ltr">ISSA 5000</div>
  <div style="display:flex;justify-content:space-between;align-items:center;margin-top:20px"><div class="bc"></div><div style="font-size:30px;font-weight:700">استاندارد بین‌المللی<br>اطمینان‌بخشی پایداری</div></div>
</div>''')
# ---- 2 IAASB (grid)
s,e=B[1],B[2]
add(s,e,f'''{grid(s,e)}
<div style="position:absolute;top:230px;left:0;right:0;text-align:center;font-size:62px;font-weight:900;color:{INK};{an('up',s+.1)}">کی نوشته؟ ✍️</div>
<div class="paper" style="top:420px;left:110px;right:110px;text-align:center;--r:2deg;{an('drop',s+.5,.55)}">
  <div class="tape" style="top:-26px;left:70px;transform:rotate(-8deg)"></div>
  <div style="font-size:120px;font-weight:900;line-height:1.1" class="ltr">IAASB</div>
  <div style="font-size:40px;font-weight:800;line-height:1.6;margin-top:14px">هیئت بین‌المللی استانداردهای<br>حسابرسی و اطمینان‌بخشی</div>
</div>
<div style="position:absolute;top:980px;left:0;right:0;text-align:center;font-size:58px;font-weight:900;color:{INK};line-height:1.5;{an('up',s+3.6)}">همون که<br><span class="out" style="font-size:96px">استانداردهای حسابرسی</span><br>رو می‌نویسه 📚</div>''')
# ---- 3 when (grid + calendar)
s,e=B[2],B[3]; l3=L[2][0]
add(s,e,f'''{grid(s,e)}
<div style="position:absolute;top:220px;left:0;right:0;text-align:center;font-size:110px;font-weight:900;color:{INK};{an('stampIn',l3-.05,.4)}"><span style="display:inline-block;transform:rotate(0deg)">از کِی؟ ⏳</span></div>
<div class="paper" style="top:470px;left:300px;width:480px;padding:0;text-align:center;--r:-4deg;{an('drop',l3+.9,.5)}">
  <div style="background:{RED};color:#fff;font-size:56px;font-weight:900;padding:14px 0" class="ltr">DEC</div>
  <div style="font-size:200px;font-weight:900;line-height:1.15">{fa(15)}</div>
  <div style="font-size:60px;font-weight:900;padding-bottom:16px">{fa(2026)}</div>
</div>
<div style="position:absolute;top:1040px;left:80px;right:80px;text-align:center;font-size:46px;font-weight:800;color:{INK};line-height:1.6;{an('up',l3+1.8)}">برای دوره‌هایی که <span style="background:#FFD21F;padding:0 10px">از این تاریخ به بعد شروع</span> می‌شن</div>
<div style="position:absolute;top:1250px;left:0;right:0;text-align:center;{an('slideIn',l3+4.3)}"><span class="strip k" style="font-size:62px;--r:-2deg;display:inline-block;transform:rotate(-2deg)">بیشتر شرکت‌ها ← گزارش {fa(2027)}</span></div>''')
# ---- 4 replaces ISAE 3000 (chimney clip)
s,e=B[3],B[4]; l4=L[3][0]
add(s,e,f'''{shade}
<div style="position:absolute;top:240px;left:0;right:0;text-align:center"><span class="strip k" style="font-size:52px;--r:-1.5deg;{an('slideIn',l4+.1)}">تا امروز با استاندارد عمومی:</span></div>
<div style="position:absolute;top:420px;left:150px;right:150px;animation:rip .7s {ms(l4+4.9)} ease-in both">
 <div class="paper" style="position:relative;text-align:center;--r:-3deg;{an('drop',l4+.9,.5)}">
  <div class="tape" style="top:-26px;right:50px;transform:rotate(5deg)"></div>
  <div style="font-size:120px;font-weight:900;line-height:1.1;position:relative" class="ltr">ISAE 3000<div style="position:absolute;left:-4%;top:48%;height:14px;background:{RED};animation:cross .35s {ms(l4+4.3)} both"></div></div>
  <div style="font-size:34px;font-weight:700;margin-top:6px">خدمات اطمینان‌بخشی</div>
 </div></div>
<div class="paper" style="top:430px;left:150px;right:150px;text-align:center;--r:2deg;{an('drop',l4+5.4,.5)}">
  <div class="tape" style="top:-26px;left:60px;transform:rotate(-6deg)"></div>
  <div style="font-size:120px;font-weight:900;line-height:1.1" class="ltr">ISSA 5000</div>
  <div style="font-size:34px;font-weight:700;margin-top:6px">برای گزارش پایداری ✅</div>
</div>
<div style="position:absolute;top:900px;left:0;right:0;text-align:center"><span class="strip y" style="font-size:58px;--r:1.5deg;{an('slideInL',l4+5.9)}">جاش رو می‌گیره 🔄</span></div>''')
# ---- 5 two levels (grid)
s,e=B[4],B[5]; l5=L[4][0]
def lvl(top,ico,t1,t2,col,d,r):
    return f'''<div class="paper" style="top:{top}px;left:110px;right:110px;--r:{r}deg;{an('drop',d,.5)}">
  <div style="display:flex;align-items:center;gap:30px"><div style="font-size:110px">{ico}</div><div><div style="font-size:60px;font-weight:900;color:{col}">{t1}</div><div style="font-size:40px;font-weight:800;margin-top:6px">{t2}</div></div></div></div>'''
add(s,e,f'''{grid(s,e)}
<div style="position:absolute;top:240px;left:0;right:0;text-align:center;font-size:72px;font-weight:900;color:{INK};{an('up',l5)}">دو سطح داره 👇</div>
{lvl(470,'🔎','اطمینان محدود','سبک‌تر',GRN,l5+.7,-2)}
{lvl(860,'🔬','اطمینان معقول','هم‌سطح حسابرسی',RED,l5+2.3,1.5)}''')
# ---- 6 not only accountants (review clip)
s,e=B[5],B[6]; l6=L[5][0]
add(s,e,f'''{shade}
<div style="position:absolute;top:240px;left:0;right:0;text-align:center"><span class="strip y" style="font-size:56px;--r:-2deg;{an('slideIn',l6)}">نکته‌ی جالب 💡</span></div>
<div style="position:absolute;top:400px;left:0;right:0;text-align:center"><span class="strip k" style="font-size:54px;--r:1deg;{an('slideInL',l6+1.0)}">رسیدگی‌کننده لازم نیست</span></div>
<div style="position:absolute;top:530px;left:0;right:0;text-align:center"><span class="strip k" style="font-size:54px;--r:-1deg;{an('slideIn',l6+1.6)}">حسابدار باشه 🤯</span></div>
<div class="paper" style="top:780px;left:130px;right:130px;text-align:center;--r:-2deg;{an('drop',l6+3.4,.5)}">
  <div class="tape" style="top:-26px;right:60px;transform:rotate(7deg)"></div>
  <div style="font-size:42px;font-weight:800">ولی باید رعایت کنه:</div>
  <div style="font-size:50px;font-weight:900;line-height:1.5;margin-top:10px">استانداردهای اخلاق<br>اطمینان‌بخشی پایداری</div>
  <div style="font-size:70px;font-weight:900;margin-top:8px" class="ltr">IESSA</div>
</div>''')
# ---- 7 law (earth clip)
s,e=B[6],B[7]; l7=L[6][0]
add(s,e,f'''<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.2),transparent 40%,rgba(0,0,0,.5))"></div>
<div style="position:absolute;top:260px;left:0;right:0;text-align:center"><span class="strip" style="font-size:64px;--r:-2deg;{an('slideIn',l7)}">اجباریه یا نه؟ 🤔</span></div>
<div style="position:absolute;top:1080px;left:0;right:0;text-align:center"><span class="stamp" style="font-size:62px;animation:stampIn .4s {ms(l7+1.9)} both">قانون هر کشور ⚖️</span></div>''')
# ---- 8 market (grid)
s,e=B[7],B[8]; l8=L[7][0]
add(s,e,f'''{grid(s,e)}
<div style="position:absolute;top:260px;left:0;right:0;text-align:center;{an('up',l8)}"><span class="strip k" style="font-size:96px;display:inline-block;transform:rotate(-2deg)">خلاصه 🧾</span></div>
<div style="position:absolute;top:470px;left:0;right:0;text-align:center;font-size:56px;font-weight:900;color:{INK};{an('up',l8+.6)}">برای حسابرس‌ها:</div>
<div class="paper" style="top:640px;left:120px;width:400px;text-align:center;--r:-4deg;{an('drop',l8+1.1,.5)}"><div style="font-size:110px">📈</div><div style="font-size:50px;font-weight:900;color:{GRN}">بازار جدید</div></div>
<div class="paper" style="top:720px;right:120px;width:400px;text-align:center;--r:4deg;{an('drop',l8+2.4,.5)}"><div style="font-size:110px">⚔️</div><div style="font-size:50px;font-weight:900;color:{RED}">رقیب جدید</div></div>''')
# ---- 9 CTA + logo (grid)
s,e=B[8],T; l9=L[8][0]
add(s,L[8][1]+.2,f'''{grid(s,e)}
<div style="position:absolute;top:300px;left:0;right:0;text-align:center"><span class="strip k" style="font-size:58px;--r:-2deg;{an('slideIn',l9)}">قسمت بعد ⏭️</span></div>
<div class="paper" style="top:500px;left:120px;right:120px;text-align:center;--r:1.5deg;{an('drop',l9+.8,.5)}">
  <div class="tape" style="top:-26px;left:60px;transform:rotate(-6deg)"></div>
  <div style="font-size:54px;font-weight:900;line-height:1.5">🔎 محدود <span style="color:{RED}">در برابر</span> معقول 🔬</div>
  <div style="font-size:40px;font-weight:800;margin-top:8px">با یه مثال ساده</div>
</div>
<div style="position:absolute;top:960px;left:0;right:0;text-align:center"><span class="strip y" style="font-size:66px;--r:-1deg;{an('slideInL',l9+4.2)}">فالو کن که از دستت نره 🔔</span></div>''')
s=L[8][1]+.2
add(s,T,f'''<div style="position:absolute;inset:0;background:{INK}"></div>
<div class="c" style="top:820px;height:140px"><div style="border:5px solid #fff;padding:12px 40px;font-size:76px;font-weight:900;color:#fff;letter-spacing:2px;animation:zin .35s {ms(s)} both" class="ltr">ACCOUNTINNO</div></div>
<div class="c" style="top:990px;height:80px"><div style="font-size:40px;font-weight:700;color:#ddd;animation:up .3s {ms(s+.3)} both">حسابداری، به زبون آدمیزاد ✨</div></div>''')
# ---- subtitles
SUB=["گزارش پایداری شرکت‌ها، حالا استاندارد رسیدگی مخصوص خودش رو داره: استاندارد بین‌المللی اطمینان‌بخشی پایداری، شماره‌ی ۵۰۰۰ (ISSA 5000).",
"این استاندارد رو هیئت بین‌المللی استانداردهای حسابرسی و اطمینان‌بخشی (IAASB) نوشته؛ همون نهادی که استانداردهای حسابرسی رو می‌نویسه.",
"از کِی؟ از دوره‌هایی که از ۱۵ دسامبر ۲۰۲۶ به بعد شروع می‌شن. یعنی برای بیشتر شرکت‌ها، گزارش سال ۲۰۲۷.",
"تا امروز این کار با استاندارد عمومی خدمات اطمینان‌بخشی، شماره‌ی ۳۰۰۰ (ISAE 3000)، انجام می‌شد؛ از این به بعد، برای گزارش پایداری، استاندارد جدید جاش رو می‌گیره.",
"دو سطح داره: اطمینان محدود، که سبک‌تره؛ و اطمینان معقول، که هم‌سطح حسابرسیه.",
"نکته‌ی جالب: رسیدگی‌کننده لازم نیست حسابدار باشه؛ ولی باید استانداردهای اخلاق مخصوص اطمینان‌بخشی پایداری (IESSA) رو رعایت کنه.",
"البته اینکه این رسیدگی اجباری باشه یا نه رو قانون هر کشور تعیین می‌کنه.",
"خلاصه: برای حسابرس‌ها هم بازار جدیده، هم رقیب جدید.",
"قسمت بعد: فرق اطمینان محدود و معقول، با یه مثال ساده. فالو کن که از دستت نره."]
subs=[]
for (a,b),txt in zip(L,SUB):
    txt=re.sub(r'\((I[A-Z]+(?: \d+)?)\)',lambda m:'<span class="ltr">('+m.group(1)+')</span>',txt)
    toks0=re.findall(r'<span class="ltr">[^<]*</span>|\S+',txt); toks=[]
    for w_ in toks0:
        if toks and re.fullmatch(r'[.،؛:؟]+',w_): toks[-1]+=w_
        else: toks.append(w_)
    chunks=[];cur=[]
    for w_ in toks:
        cur.append(w_)
        if len(cur)>=5 or (w_.endswith(('.','؛','،',':','؟')) and len(cur)>=2): chunks.append(' '.join(cur)); cur=[]
    if cur: chunks.append(' '.join(cur))
    wl=[len(re.sub('<[^>]+>','',c)) for c in chunks]; tot=sum(wl); t=a
    for c,n in zip(chunks,wl):
        d=(b-a)*n/tot; subs.append((t,t+d,c)); t+=d
for a,b,c in subs:
    add(a,b,f'<div style="position:absolute;left:60px;right:60px;top:1600px;text-align:center"><span style="display:inline-block;background:rgba(20,20,20,.86);color:#fff;font-size:44px;font-weight:800;padding:10px 28px;border-radius:14px;line-height:1.5">{c}</span></div>')
src='<div style="position:absolute;bottom:60px;left:0;right:0;text-align:center;font-size:24px;font-weight:700;color:#999;z-index:9;text-shadow:0 1px 3px #000">منبع: <span class="ltr">IAASB · IESBA (ifac.org)</span> · آموزشی</div>'
(D/'reel.html').write_text(f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{css}{''.join(kf)}</style></head><body>{''.join(layers)}{src}</body></html>")
json.dump(B,open(D/'scenes.json','w'))
print('ok',len(layers),B)
