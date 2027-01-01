import json,random,base64
D=json.load(open('/home/claude/icf/package/icons.json')); I=D['icons']
def ic(n,w,st=''):
    if n not in I: raise SystemExit([k for k in I if n.split('-')[0] in k][:20])
    b=I[n]['body'].replace('id="','id="%s_'%n).replace('url(#','url(#%s_'%n).replace('href="#','href="#%s_'%n)
    return f'<svg viewBox="0 0 32 32" width="{w}" height="{w}" style="position:absolute;{st}">{b}</svg>'
F='/home/claude/w/node_modules/vazirmatn/fonts/ttf/Vazirmatn-'
css=''.join(f"@font-face{{font-family:V;font-weight:{w};src:url({F}{n}.ttf)}}" for w,n in [(500,'Medium'),(700,'Bold'),(900,'Black')])+'''
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:V;direction:rtl;color:#fff;background:radial-gradient(ellipse 900px 700px at 50% 34%,#2a4f9a,#14285f 50%,#081235)}
.t{position:absolute;left:60px;right:60px;text-align:center}.s{position:absolute;border-radius:50%;background:#fff}
.gold{background:linear-gradient(180deg,#fff3c4,#ffd05a 45%,#e79a1c);-webkit-background-clip:text;color:transparent}
.sh{filter:drop-shadow(0 24px 22px rgba(4,10,40,.45))}'''
random.seed(27)
SB='<svg width="1080" height="1920" style="position:absolute;inset:0"><defs><linearGradient id="rb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff5a55"/><stop offset="1" stop-color="#c81f35"/></linearGradient><linearGradient id="wt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#d9d6ea"/></linearGradient></defs><path d="M480 1400Q400 1330 372 1215" fill="none" stroke="url(#rb)" stroke-width="84" stroke-linecap="round"/><path d="M330 1222L414 1192" stroke="url(#wt)" stroke-width="44" stroke-linecap="round"/><circle cx="356" cy="1150" r="46" fill="#2f9e5b"/><ellipse cx="398" cy="1160" rx="18" ry="30" fill="#2f9e5b" transform="rotate(25 398 1160)"/><path d="M425 1620Q410 1340 560 1320H660Q810 1340 795 1620Z" fill="url(#rb)"/><path d="M745 1390Q800 1450 760 1500" fill="none" stroke="#c81f35" stroke-width="78" stroke-linecap="round"/><path d="M610 1330V1620" stroke="url(#wt)" stroke-width="46"/><path d="M424 1500H798V1556H422Z" fill="#1b1d2a"/><rect x="566" y="1486" width="88" height="84" rx="14" fill="#ffd05a"/><rect x="586" y="1506" width="48" height="44" rx="6" fill="#1b1d2a"/></svg>'
def build(text):
    h=''
    for _ in range(60):
        r=random.choice([2,3,4]);h+=f'<div class="s" style="left:{random.randint(0,1080)}px;top:{random.randint(0,1100)}px;width:{r}px;height:{r}px;opacity:{random.uniform(.3,.9):.2f}"></div>'
    # string lights
    h+='<svg width="1080" height="330" style="position:absolute;top:0;left:0"><path d="M-10 90Q270 300 540 130T1090 110" fill="none" stroke="#5570b8" stroke-width="6"/>'
    col=['#ff5a4f','#ffd34d','#5ce08a','#6cc3ff','#ff8ad0']
    def q(p0,p1,p2,t): return tuple((1-t)**2*a+2*(1-t)*t*b+t*t*c for a,b,c in zip(p0,p1,p2))
    pts=[q((-10,90),(270,300),(540,130),t/6) for t in range(1,7)]+[q((540,130),(810,-40),(1090,110),t/6) for t in range(1,6)]
    for i,(x,y) in enumerate(pts):
        c=col[i%5];h+=f'<circle cx="{x}" cy="{y+28}" r="46" fill="{c}" opacity=".22"/><rect x="{x-8}" y="{y-4}" width="16" height="16" rx="3" fill="#0a1538"/><ellipse cx="{x}" cy="{y+30}" rx="17" ry="23" fill="{c}"/><ellipse cx="{x-5}" cy="{y+23}" rx="5" ry="8" fill="#fff" opacity=".6"/>'
    h+='</svg>'
    # hills
    h+='<svg width="1080" height="1920" style="position:absolute;inset:0"><defs><linearGradient id="h1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fbdf0"/><stop offset="1" stop-color="#5f86cf"/></linearGradient><linearGradient id="h2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#c3d7fa"/></linearGradient></defs><path d="M0 1330Q280 1200 560 1310T1080 1260V1920H0Z" fill="url(#h1)"/><path d="M0 1520Q330 1400 640 1480T1080 1440V1920H0Z" fill="url(#h2)"/></svg>'
    h+=ic('evergreen-tree',230,'left:20px;top:1120px;opacity:.9')+ic('evergreen-tree',180,'left:890px;top:1120px;opacity:.9')
    h+='<div class="sh">'+ic('christmas-tree',470,'left:-50px;top:1095px')+SB+ic('santa-claus',350,'left:435px;top:1040px')+ic('wrapped-gift',230,'left:815px;top:1340px')+ic('wrapped-gift',150,'left:715px;top:1455px;transform:rotate(-8deg)')+ic('snowman',260,'left:810px;top:1090px')+ic('abacus',140,'left:285px;top:1460px;transform:rotate(8deg)')+'</div>'
    h+='<svg width="1080" height="1920" style="position:absolute;inset:0"><path d="M0 1610Q260 1560 540 1585T1080 1570V1920H0Z" fill="#eef4ff"/></svg>'
    for _ in range(95):
        r=random.choice([6,8,10,14,20]);y=random.randint(200,1900)
        h+=f'<div class="s" style="left:{random.randint(-10,1080)}px;top:{y}px;width:{r}px;height:{r}px;opacity:{random.uniform(.35,.9):.2f};filter:blur({0 if r<14 else 3}px)"></div>'
    if text:
        h+='<div class="t" style="top:330px;font-size:84px;font-weight:900">سال نو میلادی مبارک</div><div class="t gold" style="top:430px;font-size:300px;font-weight:900;line-height:1.15;direction:ltr">2027</div><div class="t" style="top:775px;font-size:54px;font-weight:700;line-height:1.55">حساب‌هاتون همیشه تراز<br>سودتون هم نقد، نه نسیه!</div>'
    h+='<div class="t" style="top:300px"><span style="display:inline-block;direction:ltr;border:4px solid #ffd05a;color:#ffe08a;border-radius:22px;padding:10px 44px;font-weight:900;font-size:56px;letter-spacing:3px">ACCOUNTINNO</span></div>' if not text else '<div class="t" style="top:972px"><span style="display:inline-block;direction:ltr;border:4px solid #ffd05a;border-radius:20px;padding:6px 36px;font-weight:900;font-size:46px;letter-spacing:3px;color:#ffe08a">ACCOUNTINNO</span></div>'
    return h
