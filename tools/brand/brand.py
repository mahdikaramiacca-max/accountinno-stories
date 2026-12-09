"""ACCOUNTINNO brand kit v1 (9 Dec 2026) — tokens + reusable story/reel building blocks.
Safe zones @1080x1920: Story: keep text inside y 250..1580 (IG header on top, reply bar at bottom).
Reel: keep text inside y 220..1500 and x 60..900 (caption/buttons bottom & right). Cover: key content in 3:4 crop y 240..1680."""
import pathlib
F='file:///home/claude/stories/fonts/package/fonts/ttf/Vazirmatn-'
A='file:///home/claude/stories/assets3d/'
TOK=dict(paper='#F4EFE4',grid='#cfdbe3',ink='#141414',yellow='#FFD21F',red='#E5383B',orange='#E08A00',green='#1E9E62',
         muted='#9aa3ad',navy='#0b111b',navy2='#1d2a3f',gold='#D4AF6A',lime='#D8F31B',white='#FFFFFF')
SCALE=dict(hero=200,h1=72,h2=56,body=38,small=30,min=26)
fa=lambda n: str(n).translate(str.maketrans("0123456789","۰۱۲۳۴۵۶۷۸۹"))
def css(theme='paper'):
    t=TOK
    bg=(f"background-color:{t['paper']};background-image:linear-gradient({t['grid']} 2px,transparent 2px),linear-gradient(90deg,{t['grid']} 2px,transparent 2px);background-size:60px 60px"
        if theme=='paper' else f"background:radial-gradient(ellipse at 50% 30%,{t['navy2']} 0%,{t['navy']} 70%);color:#F3EEE3")
    return f"""<style>
@font-face{{font-family:V;src:url({F}Black.ttf);font-weight:900}}@font-face{{font-family:V;src:url({F}ExtraBold.ttf);font-weight:800}}
@font-face{{font-family:V;src:url({F}Bold.ttf);font-weight:700}}@font-face{{font-family:V;src:url({F}Medium.ttf);font-weight:500}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;font-family:V,sans-serif;direction:ltr}}
body{{{bg}}}
.vig{{position:absolute;inset:0;background:radial-gradient(circle at 50% 45%,transparent 55%,rgba(60,40,10,.18))}}
.w{{position:absolute;inset:0;direction:rtl}} .ltr{{direction:ltr;unicode-bidi:isolate;display:inline-block}}
.paper{{position:absolute;background:#fff;box-shadow:0 22px 40px rgba(0,0,0,.22);padding:30px 36px;color:{t['ink']};box-sizing:border-box}}
.tape{{position:absolute;width:160px;height:50px;background:rgba(255,226,120,.82)}}
.strip{{display:inline-block;font-weight:900;padding:6px 26px 14px;box-shadow:0 14px 26px rgba(0,0,0,.28);color:{t['ink']};background:#fff}}
.k{{background:{t['ink']};color:#fff}} .y{{background:{t['yellow']}}}
.stamp{{display:inline-block;border:8px solid {t['red']};color:{t['red']};border-radius:14px;padding:4px 24px;font-weight:900;background:rgba(255,255,255,.88)}}
.c{{position:absolute;left:0;right:0;text-align:center}}
.e3{{position:absolute;z-index:5;filter:drop-shadow(0 16px 18px rgba(0,0,0,.25))}}
.tag{{position:absolute;top:260px;right:70px;font-size:28px;font-weight:800;padding:6px 20px;background:#fff;box-shadow:0 8px 16px rgba(0,0,0,.15);color:{t['ink']}}}
.hand{{position:absolute;top:262px;left:70px;font-size:24px;font-weight:700;color:#777}}
@keyframes drop{{0%{{opacity:0;transform:translateY(-140px) rotate(var(--r,0deg)) scale(1.15)}}60%{{opacity:1}}100%{{opacity:1;transform:rotate(var(--r,0deg))}}}}
@keyframes slideIn{{0%{{opacity:0;transform:translateX(320px) rotate(var(--r,0deg))}}100%{{opacity:1;transform:rotate(var(--r,0deg))}}}}
@keyframes slideInL{{0%{{opacity:0;transform:translateX(-320px) rotate(var(--r,0deg))}}100%{{opacity:1;transform:rotate(var(--r,0deg))}}}}
@keyframes stampIn{{0%{{opacity:0;transform:scale(2.2) rotate(-14deg)}}70%{{opacity:1;transform:scale(.94) rotate(-7deg)}}100%{{opacity:1;transform:scale(1) rotate(-7deg)}}}}
@keyframes pop{{0%{{opacity:0;transform:scale(.3) rotate(var(--r,0deg))}}70%{{opacity:1;transform:scale(1.12) rotate(var(--r,0deg))}}100%{{opacity:1;transform:scale(1) rotate(var(--r,0deg))}}}}
@keyframes bob{{0%,100%{{transform:translateY(0) rotate(var(--r,0deg))}}50%{{transform:translateY(-16px) rotate(var(--r,0deg))}}}}
@keyframes grow{{from{{transform:scaleY(0)}}to{{transform:scaleY(1)}}}}
@keyframes fin{{from{{opacity:0;transform:translateY(18px)}}to{{opacity:1;transform:none}}}}
</style>"""
def an(n,d,dur=.45): return f'animation:{n} {dur}s {int(d*1000)}ms cubic-bezier(.2,.9,.25,1.05) both'
def e3(name,x,y,size,d=0,r=0,side='left'): return f'<img class="e3" src="{A}{name}.png" style="{side}:{x}px;top:{y}px;width:{size}px;--r:{r}deg;{an("pop",d,.4)}">'
def bob(name,x,y,size,d=0,r=0,side='left'): return f'<div style="position:absolute;z-index:5;{side}:{x}px;top:{y}px;{an("pop",d,.4)}"><img class="e3" src="{A}{name}.png" style="position:relative;width:{size}px;--r:{r}deg;animation:bob 2.4s {int(d*1000)+400}ms ease-in-out infinite"></div>'
def page(body,tag='',status='',theme='paper'):
    st=f'<div class="tag" style="{an("pop",0,.3)}">{status}</div>' if status else ''
    return f"<!DOCTYPE html><html><head><meta charset='utf-8'>{css(theme)}</head><body>{'<div class=vig></div>' if theme=='paper' else ''}<div class='w'>{st}<div class='hand'><span class='ltr'>@accountinno · {tag}</span></div>{body}</div></body></html>"
def pair_chart(lab1,v1,t1,lab2,v2,t2,col,d=.5,height=560):
    """Two-bar comparison, zero-based, gap hatched in col. Fits inside a paper card ~820px tall."""
    sc=height/max(v1,v2)
    def b(lab,v,t,c,dd,extra=''):
        return f'<div style="flex:1;position:relative;height:{height+40}px"><div style="position:absolute;left:40px;right:40px;bottom:0;height:{v*sc}px;background:{c};transform-origin:bottom;animation:grow .5s {int(dd*1000)}ms cubic-bezier(.2,.9,.25,1.05) both">{extra}</div><div style="position:absolute;left:0;right:0;bottom:{v*sc+12}px;text-align:center;font-size:44px;font-weight:900;{an("pop",dd+.4,.3)}">{t}</div><div style="position:absolute;left:0;right:0;bottom:-62px;text-align:center;font-size:32px;font-weight:800">{lab}</div></div>'
    gap=abs(v2-v1)*sc
    ex=f'<div style="position:absolute;left:0;right:0;top:0;height:{gap}px;background:repeating-linear-gradient(45deg,{col} 0 12px,rgba(255,255,255,.35) 12px 20px)"></div>'
    return f'<div style="position:absolute;left:50px;right:50px;top:60px;display:flex;direction:rtl">{b(lab1,v1,t1,TOK["muted"],d)}{b(lab2,v2,t2,TOK["ink"],d+.5,ex)}</div><div style="position:absolute;left:50px;right:50px;top:{height+100}px;height:3px;background:{TOK["ink"]}"></div>'
