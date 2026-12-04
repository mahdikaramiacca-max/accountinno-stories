import pathlib
D=pathlib.Path('/home/claude/stories/reel20')
P='#5B4FD1'; CR='#FFFBF0'; INK='#2b2380'
SEC=[('A',0,3.2),('B',3.2,6.6),('C',6.6,10.6),('D',10.6,15.0),('E',15.0,18.8),('F',18.8,22.6),('G',22.6,26.2),('H',26.2,29.4),('I',29.4,33.0)]
T=33.0
def ms(x): return f"{int(round(x*1000))}ms"
def vis(n,s,e):
    a=s/T*100; b=min(e/T*100,99.99)
    return f"@keyframes v{n}{{0%{{visibility:hidden}}{a:.3f}%{{visibility:hidden}}{a+0.001:.3f}%{{visibility:visible}}{b:.3f}%{{visibility:visible}}{b+0.001:.3f}%{{visibility:hidden}}100%{{visibility:hidden}}}}"
F='file:///home/claude/stories/fonts/package/fonts/ttf/Vazirmatn-'
css=f"""
@font-face{{font-family:V;src:url({F}Black.ttf);font-weight:900}}@font-face{{font-family:V;src:url({F}Bold.ttf);font-weight:700}}@font-face{{font-family:V;src:url({F}Medium.ttf);font-weight:500}}@font-face{{font-family:V;src:url({F}Light.ttf);font-weight:300}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:{P};font-family:V;direction:rtl;color:#fff}}
.sec{{position:absolute;inset:0;overflow:hidden;visibility:hidden}}
.c{{position:absolute;left:0;right:0;display:flex;justify-content:center;align-items:center;text-align:center}}
.ltr{{direction:ltr;unicode-bidi:isolate;display:inline-block}}
*{{animation-fill-mode:both;animation-timing-function:cubic-bezier(.22,1,.36,1)}}
.tagl{{position:absolute;top:150px;left:0;right:0;text-align:center;font-size:30px;font-weight:700;opacity:.8}}
@keyframes draw{{from{{stroke-dashoffset:var(--L)}}to{{stroke-dashoffset:0}}}}
@keyframes reveal{{from{{clip-path:inset(0 0 0 100%)}}to{{clip-path:inset(0 0 0 0)}}}}
@keyframes popin{{from{{opacity:0;transform:scale(.3)}}to{{opacity:1;transform:scale(1)}}}}
@keyframes ripple{{from{{transform:scale(.2);opacity:.9}}to{{transform:scale(2.6);opacity:0}}}}
@keyframes up{{from{{opacity:0;transform:translateY(60px)}}to{{opacity:1;transform:none}}}}
@keyframes cardin{{from{{transform:translateY(120%) rotate(6deg)}}to{{transform:none}}}}
@keyframes grow{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
@keyframes knob{{from{{transform:translateX(0)}}to{{transform:translateX(-88px)}}}}
@keyframes tgbg{{from{{background:#ffffff33}}to{{background:#5be3a0}}}}
@keyframes marq{{from{{transform:translateX(-35%)}}to{{transform:translateX(5%)}}}}
@keyframes barw{{from{{width:0}}to{{width:100%}}}}
@keyframes flipin{{from{{transform:rotateY(-90deg);opacity:0}}to{{transform:none;opacity:1}}}}
"""
for n,s,e in SEC: css+=vis(n,s,e)+"\n"
S={}
s=0
S['A']=f"""<div class="c" style="top:820px;height:160px">
<svg width="900" height="150" style="position:absolute"><rect x="5" y="5" width="890" height="140" rx="70" fill="none" stroke="#fff" stroke-width="4" style="--L:2100;stroke-dasharray:2100;animation:draw .9s {ms(s+.05)} both"/></svg>
<div style="font-size:54px;font-weight:700;animation:reveal .9s {ms(s+.3)} both">یه استاندارد جدید IFRS اومده…</div></div>
<div class="c" style="top:1030px;height:100px"><span style="font-size:48px;font-weight:300;animation:up .4s {ms(s+1.5)} both">که خیلیا اسمشم نشنیدن 👀</span></div>"""
s=3.2
rip=''.join(f'<div style="position:absolute;left:290px;top:710px;width:500px;height:500px;border:3px solid #ffffff55;border-radius:50%;animation:ripple 2.4s {ms(s+i*.5)} linear both"></div>' for i in range(5))
S['B']=rip+f"""<div class="c" style="top:820px;height:280px"><div style="width:520px;height:520px;border-radius:50%;background:#fff;color:{INK};display:flex;flex-direction:column;align-items:center;justify-content:center;animation:popin .5s {ms(s)} both">
<span class="ltr" style="font-size:150px;font-weight:900;line-height:1">IFRS 20</span>
<span style="font-size:30px;font-weight:700;margin-top:16px;max-width:420px;animation:up .4s {ms(s+.6)} both">دارایی‌ها و بدهی‌های تنظیمی</span></div></div>
<div class="c" style="top:1340px;height:80px"><span style="background:#ffffff26;border-radius:40px;padding:10px 30px;font-size:34px;font-weight:700;animation:up .4s {ms(s+1.0)} both">✅ صادرشده · IASB · ۲۷ مه ۲۰۲۶</span></div>"""
s=6.6
items=[('⚡','برق'),('💧','آب'),('🔥','گاز')]
tiles=''.join(f'<div style="width:240px;height:240px;border-radius:40px;background:#fff;color:{INK};display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:110px;animation:popin .35s {ms(s+.5+i*.25)} both">{e}<span style="font-size:40px;font-weight:900">{t}</span></div>' for i,(e,t) in enumerate(items))
S['C']=f"""<div class="tagl">مال کیه؟</div>
<div class="c" style="top:560px;height:200px"><span style="font-size:52px;font-weight:900;line-height:1.5;animation:up .4s {ms(s)} both">شرکت‌هایی که ناظر تعیین می‌کنه<br><span style="background:#fff;color:{INK};padding:0 18px;border-radius:12px">چقدر</span> و <span style="background:#fff;color:{INK};padding:0 18px;border-radius:12px">کِی</span> از مشتری پول بگیرن</span></div>
<div class="c" style="top:880px;height:260px;gap:36px;flex-direction:row">{tiles}</div>
<div class="c" style="top:1240px;height:80px"><span style="font-size:36px;font-weight:500;opacity:.9;animation:up .4s {ms(s+1.5)} both">به این میگن «مقررات نرخ‌گذاری»</span></div>"""
s=10.6
S['D']=f"""<div style="position:absolute;inset:0;background:{CR}"></div>
<div style="position:absolute;left:60px;right:60px;top:480px;height:960px;background:{P};border-radius:36px;animation:cardin .5s {ms(s)} both">
 <div style="position:absolute;top:60px;left:0;right:0;text-align:center"><span style="border:3px dashed #fff;padding:8px 26px;font-size:32px;font-weight:700;animation:up .3s {ms(s+.3)} both;display:inline-block">💡 مثال فرضی</span></div>
 <div style="position:absolute;top:170px;left:0;right:0;text-align:center;font-size:56px;font-weight:900;animation:up .35s {ms(s+.4)} both">مشکل: اختلاف زمانی ⏱️</div>
 <div style="position:absolute;top:320px;right:60px;width:400px;box-sizing:border-box;background:#fff;color:{INK};border-radius:24px;padding:22px;font-size:38px;font-weight:800;text-align:center;animation:up .35s {ms(s+.8)} both"><div style="font-size:28px;opacity:.7">امسال</div>هزینه‌ی اضافه‌ی سوخت 🔥</div>
 <div style="position:absolute;top:320px;left:60px;width:400px;box-sizing:border-box;border:4px solid #fff;border-radius:24px;padding:22px;font-size:38px;font-weight:800;text-align:center;animation:up .35s {ms(s+1.2)} both"><div style="font-size:28px;opacity:.7">سال‌های بعد</div>جبران با تعرفه‌ی بالاتر ⬆️</div>
 <div style="position:absolute;top:560px;left:60px;right:60px;height:10px;background:#FFD23F;border-radius:6px;transform-origin:right;animation:grow .6s {ms(s+1.6)} both"></div>
 <div style="position:absolute;top:640px;left:40px;right:40px;text-align:center;font-size:44px;font-weight:900;line-height:1.6;animation:up .4s {ms(s+2.2)} both">بدون قاعده‌ی خاص:<br>سود امسال کم 📉 · سال بعد زیاد 📈</div>
</div>"""
s=15.0
S['E']=f"""<div style="position:absolute;inset:0;background:{CR}"></div>
<div style="position:absolute;left:60px;right:60px;top:560px;height:800px;background:{P};border-radius:36px;animation:cardin .5s {ms(s)} both">
 <div style="position:absolute;top:110px;left:0;right:0;text-align:center"><span style="background:#fff;color:{INK};font-size:48px;font-weight:900;padding:10px 32px;border-radius:14px;display:inline-block;animation:up .35s {ms(s+.3)} both">اصل IFRS 20 🎯</span></div>
 <div style="position:absolute;top:300px;left:50px;right:50px;text-align:center;font-size:48px;font-weight:800;line-height:1.7;animation:up .4s {ms(s+.7)} both">کل جبرانِ مجاز رو<br>توی <span style="color:#FFD23F">همون دوره‌ای</span> شناسایی کن<br>که خدمت رو ارائه دادی ✅</div>
 <div style="position:absolute;bottom:60px;left:0;right:0;text-align:center;font-size:30px;font-weight:500;opacity:.8;animation:up .4s {ms(s+1.6)} both">منبع: IASB</div>
</div>"""
s=18.8
S['F']=f"""<div style="position:absolute;inset:0;background:{CR}"></div>
<div style="position:absolute;left:60px;right:60px;top:460px;height:480px;background:#0a7d4f;border-radius:36px;animation:cardin .45s {ms(s)} both;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 40px">
 <div style="font-size:64px;font-weight:900;animation:up .35s {ms(s+.3)} both">⬆️ دارایی تنظیمی</div>
 <div style="font-size:38px;font-weight:700;margin-top:20px;line-height:1.6;animation:up .35s {ms(s+.6)} both">حقِ اینکه در آینده<br>مبلغ بیشتری از مشتری بگیری</div></div>
<div style="position:absolute;left:60px;right:60px;top:990px;height:480px;background:#D7263D;border-radius:36px;animation:cardin .45s {ms(s+1.0)} both;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 40px">
 <div style="font-size:64px;font-weight:900;animation:up .35s {ms(s+1.3)} both">⬇️ بدهی تنظیمی</div>
 <div style="font-size:38px;font-weight:700;margin-top:20px;line-height:1.6;animation:up .35s {ms(s+1.6)} both">تعهدِ اینکه در آینده<br>مبلغی رو به مشتری برگردونی</div></div>"""
s=22.6
S['G']=f"""<div class="tagl">افشا 📋</div>
<div style="position:absolute;top:300px;left:0;white-space:nowrap;font-size:200px;font-weight:900;color:transparent;-webkit-text-stroke:3px #ffffff66;direction:ltr;animation:marq 3.4s {ms(s)} linear both">IFRS 20 · IFRS 20 · IFRS 20</div>
<div class="c" style="top:640px;height:500px;flex-direction:column;gap:22px">
 {''.join(f'<div style="background:#fff;color:{INK};border-radius:20px;padding:16px 40px;font-size:44px;font-weight:900;animation:up .3s {ms(s+.3+i*.3)} both">{t}</div>' for i,t in enumerate(['دارایی‌های تنظیمی','بدهی‌های تنظیمی','درآمد تنظیمی','هزینه‌ی تنظیمی']))}
</div>
<div class="c" style="top:1260px;height:120px"><span style="font-size:40px;font-weight:700;line-height:1.6;animation:up .4s {ms(s+1.8)} both">تا سرمایه‌گذار اثر اختلاف زمانی<br>روی سود و وضعیت مالی رو ببینه 🔍</span></div>"""
s=26.2
S['H']=f"""<div style="position:absolute;inset:0;background:#0d0c14"></div>
<div class="c" style="top:560px;height:120px"><span style="font-size:44px;font-weight:700;color:#cfc9ff;animation:up .35s {ms(s)} both">از کِی؟</span></div>
<div class="c" style="top:700px;height:240px"><span style="font-size:150px;font-weight:900;animation:popin .45s {ms(s+.3)} both">۱ ژانویه ۲۰۲۹</span></div>
<div class="c" style="top:1000px;height:90px"><span style="font-size:44px;font-weight:700;animation:up .35s {ms(s+.8)} both">به‌کارگیری زودتر هم مجازه ✅</span></div>
<div class="c" style="top:1110px;height:90px"><span style="font-size:40px;font-weight:500;color:#cfc9ff;animation:up .35s {ms(s+1.2)} both">و جای <span class="ltr">IFRS 14</span> رو می‌گیره</span></div>"""
s=29.4
S['I']=f"""<div style="position:absolute;inset:0;background:#0d0c14"></div>
<div class="c" style="top:600px;height:200px"><span style="font-size:58px;font-weight:900;line-height:1.5;animation:up .35s {ms(s)} both">شرکت‌های برق و آب ما<br>آماده‌ان؟ 😅</span></div>
<div class="c" style="top:860px;height:110px"><span style="background:{P};border-radius:40px;padding:14px 44px;font-size:46px;font-weight:900;animation:popin .35s {ms(s+.5)} both">کامنت کن 👇</span></div>
<div class="c" style="top:1060px;height:120px"><span class="ltr" style="font-size:80px;font-weight:900;animation:up .35s {ms(s+.9)} both">@accountinno</span></div>
<div class="c" style="top:1190px;height:80px"><span style="font-size:40px;font-weight:700;color:#cfc9ff;animation:up .35s {ms(s+1.2)} both">حسابداری، به زبون آدمیزاد ✨ فالو کن</span></div>
<div style="position:absolute;left:240px;right:240px;top:1320px;height:8px;background:#ffffff22;border-radius:4px;overflow:hidden"><div style="height:100%;background:#fff;animation:barw 1.6s {ms(s+1.0)} both"></div></div>"""
src='<div style="position:absolute;bottom:80px;left:0;right:0;text-align:center;font-size:26px;font-weight:500;color:#9b93e6;z-index:9">منبع: <span class="ltr">IFRS Foundation · ifrs.org</span></div>'
body=''.join(f'<div class="sec" style="animation:v{n} {T}s linear 0s both">{S[n]}</div>' for n,_,_ in SEC)+src
(D/'reel.html').write_text(f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{body}</body></html>")
print('ok')
