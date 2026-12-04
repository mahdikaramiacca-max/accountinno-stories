import pathlib,random
D=pathlib.Path('/home/claude/stories/reel20c')
NV='#1F238C'; YL='#FFD21F'; DK='#0B0E1E'
T=56.0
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
@keyframes bar{{from{{transform:scaleY(0)}}to{{transform:scaleY(1)}}}}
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
