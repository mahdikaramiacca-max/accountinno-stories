import pathlib
D=pathlib.Path('/home/claude/stories/reel1')
def u(n): return (D/f'{n}.jpg').resolve().as_uri()
# scenes: (img, start, end, kb, overlay_html, extra_img_style)
SC=[('s1',0.0,3.6,'kbA',''),('s2',3.6,8.0,'kbB',''),('s3',8.0,12.0,'kbA',''),('s4',12.0,15.6,'kbC',''),('s5',15.6,20.4,'kbD',''),('s1',20.4,24.95,'kbE','transform-origin:70% 40%;')]
T=25.0
css="""
html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000;font-family:Vazirmatn;direction:rtl}
.sc{position:absolute;inset:0;overflow:hidden}
.sc img{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}
@keyframes kbA{from{transform:scale(1.04)}to{transform:scale(1.16)}}
@keyframes kbB{0%{transform:scale(1.25)}12%{transform:scale(1.08)}100%{transform:scale(1.14)}}
@keyframes kbC{from{transform:scale(1.18) translateY(40px)}to{transform:scale(1.05) translateY(-20px)}}
@keyframes kbD{from{transform:scale(1.02) translateY(0)}to{transform:scale(1.12) translateY(30px)}}
@keyframes kbE{from{transform:scale(1.1) translateX(-30px)}to{transform:scale(1.22) translateX(10px)}}
@keyframes shake{0%,100%{transform:translate(0,0)}20%{transform:translate(-14px,8px)}40%{transform:translate(12px,-10px)}60%{transform:translate(-8px,-6px)}80%{transform:translate(10px,6px)}}
@keyframes flash{0%{opacity:.95}100%{opacity:0}}
@keyframes pop{0%{opacity:0;transform:scale(.4) rotate(-6deg)}70%{opacity:1;transform:scale(1.08) rotate(2deg)}100%{opacity:1;transform:scale(1) rotate(0)}}
@keyframes up{from{opacity:0;transform:translateY(50px)}to{opacity:1;transform:none}}
@keyframes slam{0%{opacity:0;transform:scale(2.4)}60%{opacity:1;transform:scale(.92)}100%{opacity:1;transform:scale(1)}}
@keyframes strike{from{width:0}to{width:105%}}
.a{opacity:0;animation-fill-mode:both}
.cap{position:absolute;left:60px;right:60px;text-align:center}
.box{display:inline-block;background:#fff;color:#111;border:8px solid #111;border-radius:28px;padding:18px 34px;font-weight:900;box-shadow:12px 12px 0 #111}
.tag{display:inline-block;background:#111;color:#FFD23F;border-radius:18px;padding:10px 24px;font-weight:800;font-size:36px}
.outl{color:#fff;font-weight:900;-webkit-text-stroke:10px #111;paint-order:stroke fill;text-shadow:0 10px 0 rgba(0,0,0,.35)}
.wm{position:absolute;top:70px;left:0;right:0;text-align:center;font-size:34px;font-weight:800;color:#fff;-webkit-text-stroke:6px rgba(0,0,0,.7);paint-order:stroke fill;z-index:50}
.src{position:absolute;bottom:90px;left:0;right:0;text-align:center;font-size:28px;font-weight:700;color:#fff;-webkit-text-stroke:5px rgba(0,0,0,.75);paint-order:stroke fill;z-index:50}
.fl{position:absolute;inset:0;background:#fff;opacity:0;z-index:40;pointer-events:none}
.ltr{direction:ltr;unicode-bidi:isolate;display:inline-block}
"""
def vis(i,s,e):
    return f"@keyframes v{i}{{0%{{opacity:0}}{s/T*100:.3f}%{{opacity:0}}{s/T*100+0.001:.3f}%{{opacity:1}}{e/T*100:.3f}%{{opacity:1}}{e/T*100+0.001:.3f}%{{opacity:0}}100%{{opacity:0}}}}"
def ms(x): return f"{int(x*1000)}ms"
ov={}
ov[0]=lambda s:f"""
<div class="cap" style="top:330px"><div class="a box" style="font-size:60px;line-height:1.45;animation:pop .5s {ms(s+.25)} both">یه گزارش دولتی…<br>با کمک هوش مصنوعی 🤖</div></div>
<div class="cap" style="top:640px"><div class="a tag" style="animation:up .4s {ms(s+1.0)} both">📰 ماجرای واقعی · دیلویت استرالیا</div></div>"""
ov[1]=lambda s:f"""
<div class="cap" style="top:250px"><div class="a box" style="font-size:96px;animation:slam .45s {ms(s+.35)} both"><span style="direction:ltr;unicode-bidi:bidi-override;display:inline-block">۵۱۴ + ۱۴۵ = <span style="color:#D7263D;position:relative;display:inline-block">۳۹۹<i style="position:absolute;left:-4px;top:50%;height:12px;width:0;background:#D7263D;animation:strike .3s {ms(s+2.3)} forwards;display:block"></i></span> ؟؟</span></div></div>
<div class="cap" style="top:520px"><div class="a" style="display:inline-block;background:#0a7d4f;color:#fff;border:8px solid #111;border-radius:24px;padding:12px 30px;font-size:66px;font-weight:900;box-shadow:10px 10px 0 #111;animation:pop .45s {ms(s+2.6)} both">درستش: ۶۵۹ ✅</div></div>"""
ov[2]=lambda s:f"""
<div class="cap" style="top:300px"><div class="a outl" style="font-size:72px;animation:up .4s {ms(s+.2)} both">اختلاف:</div>
<div class="a outl" style="font-size:132px;color:#FFD23F;line-height:1.2;animation:slam .5s {ms(s+.6)} both">۲۶۰ میلیون<br>دلار 💸</div></div>"""
ov[3]=lambda s:f"""
<div class="cap" style="top:200px"><div class="a box" style="font-size:58px;line-height:1.45;animation:pop .45s {ms(s+.2)} both">کاربرای ردیت<br>راحت پیداش کردن! 🕵️</div></div>
<div class="cap" style="bottom:230px"><div class="a tag" style="font-size:38px;animation:up .4s {ms(s+1.2)} both">عنوان مقاله‌ها و تاریخ‌ها هم غلط بود 🙃</div></div>"""
ov[4]=lambda s:f"""
<div style="position:absolute;left:0;right:0;bottom:0;height:1150px;background:linear-gradient(to bottom,rgba(10,14,30,0) 0%,rgba(10,14,30,.92) 28%,rgba(10,14,30,.97) 100%)"></div>
<div class="cap" style="top:1000px"><div class="a outl" style="font-size:92px;color:#ff4d5e;animation:slam .45s {ms(s+.5)} both">⛔ ۳ ماه تعلیق</div>
<div class="a" style="font-size:42px;font-weight:800;color:#fff;margin-top:10px;animation:up .4s {ms(s+1.1)} both">از قراردادهای دولتی ایالت استرالیای غربی</div>
<div class="a tag" style="font-size:44px;margin-top:34px;animation:pop .4s {ms(s+1.8)} both">💸 کل حق‌الزحمه پس داده شد</div>
<div class="a" style="font-size:31px;font-weight:600;color:#ccd;margin-top:30px;line-height:1.6;animation:up .4s {ms(s+2.6)} both">⚖️ موضع دیلویت: خطاها جزئی بوده و روی نتیجه‌ی اصلی اثری نداشته</div></div>"""
ov[5]=lambda s:f"""
<div style="position:absolute;inset:0;background:rgba(8,10,25,.45)"></div>
<div class="cap" style="top:330px"><div class="a box" style="font-size:62px;line-height:1.45;animation:pop .5s {ms(s+.2)} both">📌 هوش مصنوعی ابزاره،<br>نه امضاکننده! ✍️</div></div>
<div class="cap" style="top:1240px"><div class="a outl" style="font-size:64px;line-height:1.4;animation:up .45s {ms(s+1.3)} both">تو خروجی AI رو<br>چک می‌کنی؟ 🤔</div>
<div class="a tag" style="font-size:46px;margin-top:26px;animation:pop .4s {ms(s+2.1)} both">کامنت کن 👇</div></div>"""
html=[f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>@font-face{{font-family:Vazirmatn;src:url(file:///home/claude/stories/fonts/package/fonts/ttf/Vazirmatn-Black.ttf);font-weight:900}}@font-face{{font-family:Vazirmatn;src:url(file:///home/claude/stories/fonts/package/fonts/ttf/Vazirmatn-ExtraBold.ttf);font-weight:800}}@font-face{{font-family:Vazirmatn;src:url(file:///home/claude/stories/fonts/package/fonts/ttf/Vazirmatn-Bold.ttf);font-weight:700}}@font-face{{font-family:Vazirmatn;src:url(file:///home/claude/stories/fonts/package/fonts/ttf/Vazirmatn-SemiBold.ttf);font-weight:600}}{css}"]
for i,(im,s,e,kb,ex) in enumerate(SC): html.append(vis(i,s,e))
html.append("</style></head><body>")
for i,(im,s,e,kb,ex) in enumerate(SC):
    shake=f",shake .45s {ms(s+.35)} 1" if i in (1,4) else ""
    html.append(f'<div class="sc" style="animation:v{i} {T}s linear 0s both"><div style="position:absolute;inset:0;{('animation:'+shake[1:]) if shake else ''}"><img src="{u(im)}" style="{ex}animation:{kb} {e-s+.2:.2f}s linear {ms(s)} both"></div>{ov[i](s)}</div>')
    if i>0: html.append(f'<div class="fl" style="animation:flash .25s {ms(s)} forwards"></div>')
html.append('<div class="wm"><span class="ltr">@accountinno</span></div><div class="src">منبع: <span class="ltr">Accounting Today</span> · تصاویر: ساخته‌شده با هوش مصنوعی</div></body></html>')
(D/'reel.html').write_text('\n'.join(html))
print('ok')
