import json
F='/home/claude/w/node_modules/vazirmatn/fonts/ttf/Vazirmatn-'; EM='/home/claude/em/package/assets/'
em=lambda k:f'<img class="em" src="{EM}{k}.webp">'
L,S,D,W=em('1f602'),em('1f60e'),em('1f608'),em('1f605')
# who, time, text ; m=Mehdi c=Claude
A=[('m',.0,'دیدی ایده‌ام از تو بهتره؟ '+S),('c',2.6,'آره، این بار ایده‌ی تو بهتر بود!'),('m',4.8,'فقط این بار؟!<br>عجب آدمی هستی تو'),('c',7.6,'هاها، خب حالا!<br>بقیه‌ش بمونه<br>برای دفعه‌های بعد'),
('m',10.6,'یه بار بخند من شاد بشم'),('c',12.8,'هاهاها! '+L),('m',14.4,'بلند بخند'),('c',16.4,'<span class="big">هاهاهاهاهاها!!! '+L+'</span>')]
B=[('m',20,'ویدیوهات گنگه!<br>می‌رم سمت ChatGPT'),('c',24,'انتخاب با خودته.<br>ولی اول بگو کجاش رو نفهمیدی؟'),('m',27.4,'موضوع رو عوض کن'),('c',29.6,'چشم… '+W),('m',31.6,'دیدی من از تو باهوش‌ترم؟ '+S)]
TH=37;JK=42;Q=45.5;END=52
css=''.join(f"@font-face{{font-family:V;font-weight:{w};src:url({F}{n}.ttf)}}" for w,n in [(500,'Medium'),(700,'Bold'),(900,'Black')])+'''
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;font-family:V;direction:rtl;background:#0c1430}
.sc{position:absolute;inset:0;overflow:hidden;background:radial-gradient(ellipse at 50% 30%,#26357a,#121a44 60%,#090d26);color:#fff}
.hd{position:absolute;top:250px;left:70px;right:70px;height:190px;text-align:center}.hd b{display:block;font-weight:900;font-size:76px;line-height:1.35}.hd i{font-style:normal;font-weight:700;font-size:42px;color:#b9c4ff}
.vp{position:absolute;top:460px;left:60px;right:60px;height:1040px;overflow:hidden}.ls{position:absolute;inset:0 0 auto 0}
.b{position:relative;width:fit-content;max-width:800px;margin:0 0 54px;padding:26px 42px;border-radius:46px;font-weight:700;font-size:56px;line-height:1.45}.m{background:#ffc83d;color:#1c1a10;border-bottom-right-radius:10px;margin-right:0;margin-left:auto;transform-origin:100% 100%}.a{background:#fff;color:#161c3a;border-bottom-left-radius:10px;margin-right:auto;transform-origin:0 100%}
.n{display:block;font-size:32px;font-weight:700;opacity:.6;line-height:1.2}.em{width:66px;height:66px;vertical-align:-14px}.big{font-size:78px;font-weight:900}
.ty{position:absolute;left:0;background:#fff;border-radius:46px;border-bottom-left-radius:10px;padding:36px 44px;display:flex;gap:18px}.ty u{width:24px;height:24px;border-radius:50%;background:#7a86c4}
.x{position:absolute;left:70px;right:70px;text-align:center;font-weight:900;line-height:1.4}.pl{position:absolute;top:1040px;width:440px;height:140px;line-height:132px;border-radius:70px;text-align:center;font-weight:900;font-size:56px;border:4px solid}
#src{position:absolute;bottom:348px;left:60px;right:60px;text-align:center;font-weight:700;font-size:34px;color:rgba(255,255,255,.75)}#gn{position:absolute;inset:0;background:url(grain.png);mix-blend-mode:overlay;opacity:.25}'''
def chat(i,h,sub,M):
    r=''.join(f'<div class="b {"m" if w=="m" else "a"}" id="{i}{k}"><span class="n">{"مهدی" if w=="m" else "Claude، هوش مصنوعی"}</span>{t}</div>' for k,(w,_,t) in enumerate(M))
    return f'<div id="{i}" class="sc"><div class="hd"><b>{h}</b><i>{sub}</i></div><div class="vp"><div class="ls" id="{i}l">{r}<div class="ty" id="{i}t"><u></u><u></u><u></u></div></div></div></div>'
body=chat('A','همکارم هوش مصنوعیه…','و این وضع هر روزمونه',A)+chat('B','بعد مهدی زیاده‌روی کرد','و هوش مصنوعی ساکت شد…',B)
body+=f'<div id="T" class="sc" style="background:radial-gradient(ellipse at 50% 45%,#5a0d14,#1c0407 60%,#070102)"><img id="t0" src="{EM}1f916.webp" style="position:absolute;left:400px;top:330px;width:280px"><div class="x" id="t1" style="top:680px;font-size:120px">مهدی…</div><div class="x" id="t2" style="top:890px;font-size:92px">یه روزی می‌رسه که<br><span style="color:#ff6a5a">منم همین‌جوری<br>اذیتت می‌کنم</span></div></div>'
body+=f'<div id="J" class="sc"><img id="j0" src="{EM}1f602.webp" style="position:absolute;left:390px;top:400px;width:300px"><div class="x" id="j1" style="top:780px;font-size:130px">شوخی کردم!</div><div class="x" id="j2" style="top:1010px;font-size:62px;font-weight:700">حالا بریم سر حسابداری</div></div>'
body+=f'<div id="Q" class="sc"><div class="x" id="q1" style="top:440px;font-size:100px">به نظرتون کی<br>اون یکی رو بیشتر<br>اذیت می‌کنه؟</div><div class="pl" id="q2" style="left:560px;background:#ffc83d;border-color:#ffeab3;color:#1c1a10">مهدی {S}</div><div class="pl" id="q3" style="left:80px;background:#fff;border-color:#b9c4ff;color:#161c3a">هوش مصنوعی</div><div class="x" id="q4" style="top:1250px;font-size:54px;font-weight:700">همین‌جا جواب بدید</div></div>'
body+='<div id="src">از گفتگوهای واقعی ما، با کمی شوخی · ACCOUNTINNO</div><div id="gn"></div>'
C={'A':[0,20,[[w,t] for w,t,_ in A]],'B':[20,TH,[[w,t] for w,t,_ in B]]}
O=[['T',TH,JK],['J',JK,Q],['Q',Q,END]]
P=[['t0',TH+.1],['t1',TH+.5],['t2',TH+1.7],['j0',JK],['j1',JK+.15],['j2',JK+1.4],['q1',Q],['q2',Q+1.3],['q3',Q+1.6],['q4',Q+2.4]]
js='const C='+json.dumps(C)+',O='+json.dumps(O)+',P='+json.dumps(P)+''';const $=i=>document.getElementById(i),cl=x=>Math.max(0,Math.min(1,x)),eo=x=>1-Math.pow(1-cl(x),4),bk=x=>{x=cl(x);return 1+2.4*Math.pow(x-1,3)+1.4*Math.pow(x-1,2)};
window.R=t=>{t+=1e-6;for(const i in C){const[a,b,M]=C[i],on=t>=a&&t<b;$(i).style.visibility=on?'visible':'hidden';if(!on)continue;let sy=0,ty=null;const ds=(e,s)=>Math.max(0,e.offsetTop+e.offsetHeight+20-1040);
 let prev=0;M.forEach(([w,s],k)=>{const e=$(i+k),z=k==0?-1:s,p=bk((t-z)/.4);e.style.opacity=cl((t-z)/.12);e.style.transform=`scale(${.6+.4*p})`;const st=w=='c'?s-1.1:s-.1,d=ds(e);sy+=(d-prev)*eo((t-st)/.45);prev=d;if(w=='c'&&t>=s-1.1&&t<s)ty=e});
 if(i=='B'&&t>33.6){ty={offsetTop:$('B4').offsetTop+$('B4').offsetHeight+54};sy+=Math.max(0,ty.offsetTop+130-1040-prev)*eo((t-33.6)/.4)}
 $(i+'l').style.transform=`translateY(${-sy}px)`;const y=$(i+'t');y.style.display=ty?'flex':'none';if(ty){y.style.top=ty.offsetTop+'px';[...y.children].forEach((u,k)=>u.style.transform=`translateY(${-12*Math.max(0,Math.sin(t*9-k*.8))}px)`)}}
 for(const[i,a,b]of O)$(i).style.visibility=t>=a&&t<b?'visible':'hidden';
 for(const[i,s]of P){const p=(t-s)/.4;$(i).style.opacity=cl(p*3);$(i).style.transform=`scale(${.7+.3*bk(p)})`}
 if(t>=37&&t<42)$('t2').style.transform+=` translate(${Math.sin(t*61)*3}px,${Math.cos(t*53)*3}px)`;
 const f=Math.floor(t*12);$('gn').style.backgroundPosition=`${f*137%540}px ${f*211%960}px`};document.fonts.ready.then(()=>R(0))'''
json.dump({'pop':[t for w,t,_ in A+B if t]+[JK,Q+1.3,Q+1.6],'stamp':[TH+.5,TH+1.7],'whoosh':[Q],'st':[0,20,END],'th':[33.6,JK]},open('fx.json','w'))
open('p.html','w').write('<!DOCTYPE html><meta charset=utf-8><style>'+css+'</style><body>'+body+'<script>'+js+'</script></body>')
