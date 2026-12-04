import pathlib,random
D=pathlib.Path('/home/claude/stories/reel20b')
NV='#1F238C'; YL='#FFD21F'; DK='#0B0E1E'
T=34.0
F='file:///home/claude/stories/fonts/package/fonts/ttf/Vazirmatn-'
css=f"""
@font-face{{font-family:V;src:url({F}Black.ttf);font-weight:900}}@font-face{{font-family:V;src:url({F}ExtraBold.ttf);font-weight:800}}@font-face{{font-family:V;src:url({F}Bold.ttf);font-weight:700}}@font-face{{font-family:V;src:url({F}Medium.ttf);font-weight:500}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:{NV};font-family:V;direction:rtl}}
.L{{position:absolute;inset:0;overflow:hidden;visibility:hidden}}
.c{{position:absolute;left:0;right:0;display:flex;justify-content:center;align-items:center;text-align:center;flex-direction:column}}
.ltr{{direction:ltr;unicode-bidi:isolate;display:inline-block}}
*{{animation-fill-mode:both}}
@keyframes whoosh{{0%{{transform:translateX(260px) scale(1.1);filter:blur(22px);opacity:0}}100%{{transform:none;filter:blur(0);opacity:1}}}}
@keyframes whooshL{{0%{{transform:translateX(-260px) scale(1.1);filter:blur(22px);opacity:0}}100%{{transform:none;filter:blur(0);opacity:1}}}}
@keyframes drift{{from{{transform:scale(1)}}to{{transform:scale(1.09)}}}}
@keyframes zin{{from{{transform:scale(.6);filter:blur(10px);opacity:0}}to{{transform:none;filter:blur(0);opacity:1}}}}
@keyframes up{{from{{opacity:0;transform:translateY(50px)}}to{{opacity:1;transform:none}}}}
@keyframes scrollN{{from{{transform:translateY(0)}}to{{transform:translateY(-500px)}}}}
@keyframes phone{{from{{transform:perspective(1600px) rotateY(-28deg) rotateX(8deg) rotateZ(-8deg) translateY(120px);opacity:0}}to{{transform:perspective(1600px) rotateY(-16deg) rotateX(6deg) rotateZ(-6deg);opacity:1}}}}
@keyframes hl{{from{{background-size:0% 100%}}to{{background-size:100% 100%}}}}
@keyframes zap{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
@keyframes candle{{from{{transform:scaleY(0)}}to{{transform:scaleY(1)}}}}
"""
layers=[]; kf=[]
def ms(x): return f"{int(round(x*1000))}ms"
def window(i,s,e):
    a=s/T*100; b=min(e/T*100,99.99)
    kf.append(f"@keyframes w{i}{{0%{{visibility:hidden}}{a:.3f}%{{visibility:hidden}}{a+0.001:.3f}%{{visibility:visible}}{b:.3f}%{{visibility:visible}}{b+0.001:.3f}%{{visibility:hidden}}100%{{visibility:hidden}}}}")
def add(s,e,html):
    i=len(layers); window(i,s,e); layers.append(f'<div class="L" style="animation:w{i} {T}s linear 0s both">{html}</div>')
def word(s,e,txt,bg,fg,size=150,left=False,extra=''):
    an='whooshL' if left else 'whoosh'
    add(s,e,f'<div style="position:absolute;inset:0;background:{bg}"></div><div class="c" style="top:0;bottom:0"><div style="animation:{an} .2s {ms(s)} ease-out both,drift {e-s:.2f}s {ms(s)} linear both;color:{fg};font-size:{size}px;font-weight:900;line-height:1.15;{extra}">{txt}</div></div>')
# --- Seg1 0-5.6 kinetic intro
t=0.0
seq=[('یه',NV,'#fff',170),('استاندارد',"#fff",NV,150),('جدید',NV,'#fff',170),('<span class="ltr">IFRS 20</span>','#fff',NV,190),('اسمشو',NV,'#fff',160),('شنیدی؟ 🤔',NV,YL,160)]
durs=[.5,.6,.55,1.3,.6,1.95]
for k,((tx,bg,fg,sz),d) in enumerate(zip(seq,durs)):
    word(t,t+d,tx,bg,fg,sz,left=(k%2==1)); t+=d
# --- Seg2 5.6-11.2 who: dark, icons
s=5.6
add(s,11.2,f'''<div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 40%,#1b2350,{DK} 70%)"></div>
<div class="c" style="top:300px;height:200px"><div style="font-size:54px;font-weight:800;color:#fff;animation:whoosh .25s {ms(s)} ease-out both">مال کیه؟</div></div>
<div class="c" style="top:560px;height:300px;flex-direction:row;gap:60px">
 <div style="font-size:200px;animation:zin .3s {ms(s+.4)} both,zap .5s {ms(s+1)} 4">⚡</div><div style="font-size:200px;animation:zin .3s {ms(s+.7)} both">💧</div><div style="font-size:200px;animation:zin .3s {ms(s+1.0)} both">🔥</div></div>
<div class="c" style="top:930px;height:160px"><div style="font-size:100px;font-weight:900;color:{YL};animation:whoosh .25s {ms(s+1.4)} ease-out both">برق · آب · گاز</div></div>
<div class="c" style="top:1170px;height:300px"><div style="font-size:52px;font-weight:800;color:#fff;line-height:1.6;animation:up .35s {ms(s+2.4)} both">ناظر تعیین می‌کنه<br><span style="color:{YL}">چقدر</span> و <span style="color:{YL}">کِی</span> از مشتری پول بگیرن</div></div>''')
# --- Seg3 11.2-17.2 timing problem: numbers column bg
s=11.2
nums=''.join(f'<div>{random.Random(i).randint(1,999)}.{random.Random(i*7).randint(100,999)}</div>' for i in range(60))
cand=''.join(f'<div style="position:absolute;bottom:{200+random.Random(i).randint(0,500)}px;left:{60+i*48}px;width:22px;height:{random.Random(i*3).randint(80,320)}px;background:{"#2ecc71" if random.Random(i*5).random()>.45 else "#e74c3c"};opacity:.35;transform-origin:bottom;animation:candle .5s {ms(s+i*.03)} both"></div>' for i in range(20))
add(s,17.2,f'''<div style="position:absolute;inset:0;background:{DK}"></div>{cand}
<div style="position:absolute;left:640px;top:120px;font-size:64px;font-weight:700;color:#ffffff22;direction:ltr;line-height:1.5;animation:scrollN 6s {ms(s)} linear both">{nums}</div>
<div style="position:absolute;top:240px;left:0;right:0;text-align:center"><span style="border:2px solid #ffffff66;color:#ffffffcc;border-radius:30px;padding:6px 24px;font-size:30px;font-weight:700;animation:up .3s {ms(s)} both;display:inline-block">💡 مثال فرضی</span></div>
<div class="c" style="top:560px;height:200px"><div style="font-size:110px;font-weight:900;color:#fff;animation:whoosh .22s {ms(s+.2)} ease-out both">امسال:</div><div style="font-size:84px;font-weight:900;color:{YL};animation:whooshL .22s {ms(s+.8)} ease-out both">خرج اضافه 🔥</div></div>
<div class="c" style="top:930px;height:200px"><div style="font-size:110px;font-weight:900;color:#fff;animation:whoosh .22s {ms(s+2.0)} ease-out both">سال بعد:</div><div style="font-size:84px;font-weight:900;color:{YL};animation:whooshL .22s {ms(s+2.6)} ease-out both">پولش از قبض‌ها ⬆️</div></div>
<div class="c" style="top:1340px;height:120px"><div style="font-size:54px;font-weight:800;color:#fff;animation:zin .3s {ms(s+3.8)} both">سود امسال چی میشه؟ 🤔</div></div>''')
# --- Seg4 17.2-24.2 phone mockup with statement
s=17.2
row=lambda lab,val,st='': f'<div style="display:flex;justify-content:space-between;padding:14px 6px;border-bottom:2px solid #eef;font-size:30px;font-weight:700;{st}"><span>{lab}</span><span class="ltr">{val}</span></div>'
screen=f'''<div style="background:{NV};color:#fff;padding:26px 20px 18px;font-size:30px;font-weight:900;text-align:center">صورت وضعیت مالی</div>
<div style="padding:10px 22px;color:#1a1a2e">{row('موجودی نقد','•••')}{row('دارایی ثابت','•••')}
<div style="background:linear-gradient({YL},{YL}) no-repeat right/0% 100%;animation:hl .5s {ms(s+1.6)} both">{row('⬆️ دارایی تنظیمی','NEW','color:#0a5;font-weight:900')}</div>
{row('بدهی‌های جاری','•••')}
<div style="background:linear-gradient(#ffb3b3,#ffb3b3) no-repeat right/0% 100%;animation:hl .5s {ms(s+3.6)} both">{row('⬇️ بدهی تنظیمی','NEW','color:#c22;font-weight:900')}</div>{row('حقوق مالکانه','•••')}</div>'''
add(s,24.2,f'''<div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 50%,#ffffff,#dfe2ee)"></div>
<div style="position:absolute;top:150px;left:0;right:0;text-align:center"><span style="font-size:66px;font-weight:900;color:{NV};animation:whoosh .22s {ms(s)} ease-out both;display:inline-block">با <span class="ltr">IFRS 20</span> 👇</span></div>
<div style="position:absolute;left:260px;top:360px;width:560px;height:1000px;border-radius:70px;background:#111;padding:22px;box-sizing:border-box;box-shadow:40px 60px 80px #0004;animation:phone .7s {ms(s+.2)} cubic-bezier(.2,1,.3,1) both">
 <div style="width:100%;height:100%;border-radius:50px;background:#fff;overflow:hidden;position:relative">{screen}</div></div>
<div class="c" style="top:1430px;height:120px"><div style="font-size:46px;font-weight:800;color:{NV};line-height:1.5;animation:up .3s {ms(s+2.0)} both">حقِ دریافت آینده = <span style="background:{YL};padding:0 12px">دارایی تنظیمی</span></div></div>
<div class="c" style="top:1560px;height:120px"><div style="font-size:42px;font-weight:800;color:#a11;line-height:1.5;animation:up .3s {ms(s+3.9)} both">باید پس بدی؟ = بدهی تنظیمی</div></div>''')
# --- Seg5 24.2-29.0 date kinetic
t=24.2
seq=[('اجرا',NV,'#fff',170),('از','#fff',NV,170),('۱ ژانویه',NV,YL,170),('۲۰۲۹','#fff',NV,230),('جای <span class="ltr">IFRS 14</span>',NV,'#fff',120)]
durs=[.6,.5,.9,1.2,1.6]
for k,((tx,bg,fg,sz),d) in enumerate(zip(seq,durs)):
    word(t,t+d,tx,bg,fg,sz,left=(k%2==1)); t+=d
# --- Seg6 29.0-34 CTA + logo
s=29.0
add(s,31.6,f'''<div style="position:absolute;inset:0;background:{DK}"></div>
<div class="c" style="top:640px;height:300px"><div style="font-size:80px;font-weight:900;color:#fff;line-height:1.4;animation:whoosh .22s {ms(s)} ease-out both">شرکت‌های برق و آب ما</div><div style="font-size:110px;font-weight:900;color:{YL};animation:whooshL .22s {ms(s+.6)} ease-out both">آماده‌ان؟ 😅</div></div>
<div class="c" style="top:1080px;height:120px"><div style="font-size:56px;font-weight:800;color:#fff;animation:zin .3s {ms(s+1.3)} both">کامنت کن 👇</div></div>''')
s=31.6
add(s,T,f'''<div style="position:absolute;inset:0;background:{NV}"></div>
<div class="c" style="top:820px;height:140px"><div style="border:5px solid #fff;padding:12px 40px;font-size:76px;font-weight:900;color:#fff;letter-spacing:2px;animation:zin .35s {ms(s)} both" class="ltr">ACCOUNTINNO</div></div>
<div class="c" style="top:990px;height:80px"><div style="font-size:40px;font-weight:700;color:#cfd3ff;animation:up .3s {ms(s+.4)} both">حسابداری، به زبون آدمیزاد ✨ فالو کن</div></div>''')
src=f'<div style="position:absolute;bottom:70px;left:0;right:0;text-align:center;font-size:24px;font-weight:700;color:#8a90c8;z-index:9">منبع: <span class="ltr">IFRS Foundation · ifrs.org</span></div>'
(D/'reel.html').write_text(f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{css}{''.join(kf)}</style></head><body>{''.join(layers)}{src}</body></html>")
print('ok',len(layers))
