import pathlib, json, re
exec(open('/home/claude/stories/reel20c/head.py').read().replace("reel20c'","cvp'").replace('T=56.0','T=39.8'))
TM=json.load(open('/home/claude/stories/cvp/voice/times.json'))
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
B=[0.0]+[round((L[i][1]+L[i+1][0])/2,2) for i in range(6)]+[T]   # scene i: B[i]..B[i+1]
def an(name,d,dur=.45,ease='cubic-bezier(.2,.9,.25,1.05)'): return f'animation:{name} {dur}s {ms(d)} {ease} both'
shade='<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35),rgba(0,0,0,.05) 40%,rgba(0,0,0,.45))"></div>'
def grid(s,e): return f'<div class="grid" style="animation:parS {e-s:.2f}s {ms(s)} linear both"></div>'

BR='#6F4E37'
fa2=lambda s: fa(s)
# ---- 1 hook (grid), visible from frame 0
s,e=B[0],B[1]
add(s,e,f"""{grid(s,e)}
<div style="position:absolute;top:150px;right:60px"><span style="display:inline-block;background:#fff;color:#b26a00;font-size:30px;font-weight:800;padding:8px 22px;border-radius:30px;box-shadow:0 6px 14px rgba(0,0,0,.12)">💡 مثال فرضی</span></div>
<div style="position:absolute;top:330px;left:0;right:0;text-align:center;font-size:300px;line-height:1">☕</div>
<div style="position:absolute;top:690px;left:0;right:0;text-align:center"><span style="font-size:230px;font-weight:900;color:{INK};line-height:1">{fa(420)}<span style="color:{RED}">؟</span></span></div>
<div style="position:absolute;top:1010px;left:0;right:0;text-align:center"><span class="strip k" style="font-size:60px;display:inline-block;transform:rotate(-2deg)">چندتا قهوه بفروشی</span></div>
<div style="position:absolute;top:1140px;left:0;right:0;text-align:center"><span class="strip y" style="font-size:60px;display:inline-block;transform:rotate(1.5deg)">که ضرر نکنی؟ 😬</span></div>""")
# ---- 2 price (counter clip)
s,e=B[1],B[2]; l=L[1][0]
add(s,e,f"""{shade}
<div class="paper" style="top:620px;left:170px;right:170px;text-align:center;--r:-3deg;{an('drop',l+.3,.5)}">
  <div class="tape" style="top:-26px;right:60px;transform:rotate(6deg)"></div>
  <div style="font-size:40px;font-weight:800">قیمت هر فنجون ☕</div>
  <div style="font-size:120px;font-weight:900;line-height:1.2">{fa(120)}</div>
  <div style="font-size:40px;font-weight:800">هزار تومن</div>
  <div class="bc" style="margin:14px auto 0;width:260px;height:60px"></div>
</div>""")
# ---- 3 variable cost + contribution margin (latte clip)
s,e=B[2],B[3]; l=L[2][0]
add(s,e,f"""{shade}
<div class="paper" style="top:300px;left:120px;right:120px;--r:2deg;{an('drop',l+.2,.5)}">
  <div style="font-size:40px;font-weight:800;line-height:1.7">☕ قهوه + 🥛 شیر + 🥤 لیوان</div>
  <div style="font-size:64px;font-weight:900;color:{RED}">= {fa(40)} هزار تومن</div>
</div>
<div class="paper" style="top:700px;left:150px;right:150px;text-align:center;--r:-2deg;{an('drop',l+3.0,.5)}">
  <div class="tape" style="top:-26px;left:60px;transform:rotate(-6deg)"></div>
  <div style="font-size:80px;font-weight:900"><span>{fa(120)}</span> − <span>{fa(40)}</span> = <span style="color:{GRN}">{fa(80)}</span></div>
  <div style="font-size:36px;font-weight:700">هزار تومن از هر فنجون می‌مونه</div>
</div>
<div style="position:absolute;top:1120px;left:0;right:0;text-align:center"><span class="stamp" style="font-size:58px;color:{GRN};border-color:{GRN};animation:stampIn .4s {ms(l+5.0)} both">حاشیه‌ی مشارکت ✅</span></div>""")
# ---- 4 fixed costs (grid)
s,e=B[3],B[4]; l=L[3][0]
def bill(top,left,ico,t,d,r): return f'<div class="paper" style="top:{top}px;left:{left}px;width:400px;text-align:center;--r:{r}deg;{an("drop",d,.45)}"><div style="font-size:90px">{ico}</div><div style="font-size:46px;font-weight:900">{t}</div></div>'
add(s,e,f"""{grid(s,e)}
<div style="position:absolute;top:230px;left:0;right:0;text-align:center;font-size:62px;font-weight:900;color:{INK};{an('up',l)}">هزینه‌های ثابت هر ماه 🧾</div>
{bill(400,560,'🏠','اجاره',l+.3,-4)}{bill(470,120,'👩‍🍳','حقوق',l+.9,3)}{bill(760,340,'💡','قبض‌ها',l+1.5,-2)}
<div style="position:absolute;top:1120px;left:0;right:0;text-align:center"><span class="strip k" style="font-size:66px;display:inline-block;transform:rotate(-1.5deg);{an('slideIn',l+2.6)}">= {fa(33.6)} میلیون تومن</span></div>
<div style="position:absolute;top:1260px;left:0;right:0;text-align:center"><span class="strip y" style="font-size:54px;display:inline-block;transform:rotate(1deg);{an('slideInL',l+4.6)}">چه بفروشی، چه نفروشی 🤷‍♂️</span></div>""")
# ---- 5 calculation (grid)
s,e=B[4],B[5]; l=L[4][0]
add(s,e,f"""{grid(s,e)}
<div class="paper" style="top:300px;left:90px;right:90px;text-align:center;--r:-1deg;{an('drop',l+.1,.5)}">
  <div style="font-size:40px;font-weight:800;line-height:1.6">هزینه‌ی ثابت ÷ حاشیه‌ی مشارکت</div>
  <div style="font-size:62px;font-weight:900;margin-top:10px">{fa('33,600,000')} ÷ {fa('80,000')}</div>
</div>
<div style="position:absolute;top:720px;left:0;right:0;text-align:center;{an('stampIn',l+2.4,.45)}"><span style="font-size:200px;font-weight:900;color:{RED};line-height:1">{fa(420)}</span><span style="font-size:120px"> ☕</span></div>
<div style="position:absolute;top:960px;left:0;right:0;text-align:center;font-size:56px;font-weight:900;color:{INK};{an('up',l+2.8)}">فنجون در ماه</div>
<div style="position:absolute;top:1110px;left:0;right:0;text-align:center"><span class="strip k" style="font-size:58px;display:inline-block;transform:rotate(-1.5deg);{an('slideIn',l+4.2)}">≈ روزی {fa(14)} تا 📅</span></div>""")
# ---- 6 first profit (card payment clip)
s,e=B[5],B[6]; l=L[5][0]
add(s,e,f"""{shade}
<div style="position:absolute;top:330px;left:0;right:0;text-align:center"><span class="strip y" style="font-size:66px;display:inline-block;transform:rotate(-2deg);{an('slideIn',l+.1)}">فنجون {fa(421)}ام ☕</span></div>
<div style="position:absolute;top:900px;left:0;right:0;text-align:center"><span class="stamp" style="font-size:72px;color:{GRN};border-color:{GRN};animation:stampIn .4s {ms(l+1.6)} both">اولین سود! 🎉</span></div>""")
# ---- 7 break-even + CTA (customers clip)
s,e=B[6],L[6][1]+.2; l=L[6][0]
add(s,e,f"""{shade}
<div class="paper" style="top:330px;left:130px;right:130px;text-align:center;--r:-2deg;{an('drop',l+.1,.5)}">
  <div class="tape" style="top:-26px;right:60px;transform:rotate(6deg)"></div>
  <div style="font-size:40px;font-weight:800">اسم این عدد:</div>
  <div style="font-size:84px;font-weight:900;line-height:1.3">نقطه‌ی سربه‌سر ⚖️</div>
</div>
<div style="position:absolute;top:900px;left:0;right:0;text-align:center"><span class="strip k" style="font-size:52px;display:inline-block;transform:rotate(1.5deg);{an('slideInL',l+2.3)}">کافه‌ی سر کوچه‌تون روزی چندتا؟ 🤔</span></div>
<div style="position:absolute;top:1040px;left:0;right:0;text-align:center"><span class="strip y" style="font-size:58px;display:inline-block;transform:rotate(-1deg);{an('slideIn',l+4.2)}">حدست رو کامنت کن 💬</span></div>""")
s=L[6][1]+.2
add(s,T,f"""<div style="position:absolute;inset:0;background:{INK}"></div>
<div class="c" style="top:820px;height:140px"><div style="border:5px solid #fff;padding:12px 40px;font-size:76px;font-weight:900;color:#fff;letter-spacing:2px;animation:zin .35s {ms(s)} both" class="ltr">ACCOUNTINNO</div></div>
<div class="c" style="top:990px;height:80px"><div style="font-size:40px;font-weight:700;color:#ddd;animation:up .3s {ms(s+.3)} both">حسابداری، به زبون آدمیزاد ✨</div></div>""")
# ---- subtitles
SUB=["چندتا قهوه باید بفروشی که ضرر نکنی؟",
"یه کافه‌ی فرضی، هر فنجون رو ۱۲۰ هزار تومن می‌فروشه.",
"قهوه و شیر و لیوانش ۴۰ هزار تومن خرج داره؛ پس از هر فنجون ۸۰ هزار تومن می‌مونه. اسمش حاشیه‌ی مشارکته.",
"اجاره و حقوق و قبض‌ها ماهی ۳۳ میلیون و ۶۰۰ هزار تومنه؛ چه بفروشی، چه نفروشی.",
"هزینه‌ی ثابت تقسیم بر حاشیه‌ی مشارکت: ۴۲۰ فنجون در ماه؛ یعنی روزی حدود ۱۴ تا.",
"فنجون چهارصد و بیست و یکم، اولین فنجونیه که برات سود داره.",
"اسم این عدد نقطه‌ی سربه‌سره. کافه‌ی سر کوچه‌تون روزی چندتا می‌فروشه؟ حدست رو کامنت کن."]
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
src='<div style="position:absolute;bottom:60px;left:0;right:0;text-align:center;font-size:24px;font-weight:700;color:#999;z-index:9;text-shadow:0 1px 3px #000">آموزشی · مثال فرضی · حسابداری مدیریت</div>'
(D/'reel.html').write_text(f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{css}{''.join(kf)}</style></head><body>{''.join(layers)}{src}</body></html>")
json.dump(B,open(D/'scenes.json','w'))
print('ok',len(layers),B)
