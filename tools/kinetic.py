"""Kinetic typography story builder: scenes cut on the beat."""
import pathlib, sys
sys.path.insert(0,'/home/claude/stories/v'); import build
BAR=6*60/112/2   # one 6/8 bar at 112 bpm
CSS="""<style>
.sc{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 70px;opacity:0}
.w{font-weight:900;line-height:1.15}
@keyframes slam{0%{transform:scale(2.6);filter:blur(14px);opacity:0}55%{transform:scale(.94);filter:blur(0);opacity:1}75%{transform:scale(1.03)}100%{transform:scale(1)}}
@keyframes rise{0%{transform:translateY(140px);opacity:0}60%{opacity:1}100%{transform:none;opacity:1}}
@keyframes shake{0%,100%{transform:translate(0,0)}20%{transform:translate(-18px,8px)}40%{transform:translate(16px,-10px)}60%{transform:translate(-12px,-6px)}80%{transform:translate(10px,12px)}}
@keyframes wipe{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes zoomslow{from{transform:scale(1)}to{transform:scale(1.12)}}
@keyframes flash{0%{opacity:.85}100%{opacity:0}}
.hl{position:relative;display:inline-block;padding:0 22px}
.hl::before{content:'';position:absolute;inset:8% -4px;z-index:-1;transform-origin:right;animation:wipe .35s .25s both;background:var(--hl)}
.tag{position:absolute;top:250px;left:70px;font-size:28px;font-weight:800;padding:10px 20px;border-radius:12px;border:2px solid currentColor;direction:rtl}
.hand{position:absolute;top:200px;left:0;right:0;text-align:center;font-size:30px;font-weight:700;direction:ltr;color:#fff;mix-blend-mode:difference}
</style>"""
def story(scenes, path, extra=""):
    total=BAR*len(scenes); html=[]
    kf=[]
    for i,(bg,fg,inner) in enumerate(scenes):
        t0=i*BAR; t1=t0+BAR; p0=t0/total*100; p1=t1/total*100
        name=f"v{i}"
        kf.append(f"@keyframes {name}{{0%,{max(p0-0.001,0):.3f}%{{opacity:0}}{p0:.3f}%,{min(p1-0.001,100):.3f}%{{opacity:1}}{min(p1,100):.3f}%,100%{{opacity:{1 if i==len(scenes)-1 else 0}}}}}")
        inner=inner.replace("@D",f"{t0:.3f}s")
        html.append(f'<div class="sc" style="background:{bg};color:{fg};animation:{name} {total:.3f}s linear both">'
                    f'<div style="position:absolute;inset:0;background:#fff;animation:flash .18s {t0:.3f}s both;opacity:0"></div>{inner}</div>')
    body=f"<body>{CSS}<style>{''.join(kf)}</style>{''.join(html)}{extra}<div class='hand'>@accountinno · مهدی کرمی</div></body>"
    pathlib.Path(path).write_text(body); return total
