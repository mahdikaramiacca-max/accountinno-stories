s=open('/home/claude/stories/cin/p.html').read()
head=s[:s.index('</style>')]; js0=s[s.index('<script>')+8:s.index("const SC=[")]
W=880; k=W/1050; ox=110*k; oy=122*k; q=.9214*k
import json,sys
L,R,T,B=json.load(open('box.json'))
hx=ox+L*q-12; hw=(R-L)*q+24; hy=oy+T*q-12; hh=(B-T)*q+24
fx,fy=100,250
html=head+'''.scr{text-shadow:0 5px 30px rgba(0,0,0,.95),0 0 8px rgba(0,0,0,.8)}</style></head><body>
<div id="a" class="sc"><img id="sA" class="bg" src="shop.png">
<div class="t s scr" id="a1" style="top:290px;font-size:66px"></div><div class="t k r scr" id="a2" style="top:360px;font-size:400px;line-height:1.15"></div><div class="t k scr" id="a3" style="top:800px;font-size:104px"></div><div class="t scr" id="a4" style="top:1000px;font-size:70px"></div></div>
<div id="b" class="sc"><img id="wB" class="bg" src="wall.png"><div id="zB" class="f" style="transform-origin:50% 40%"><img id="fB" src="frame.png" style="width:'''+str(W)+'''px;left:'''+str(fx)+'''px;top:'''+str(fy)+'''px"><div id="hB" style="position:absolute;left:'''+f'{fx+hx:.0f}px;top:{fy+hy:.0f}px;width:{hw:.0f}px;height:{hh:.0f}px'+''';border:7px solid #ff2a20;border-radius:16px;background:rgba(255,30,20,.2);box-shadow:0 0 60px rgba(255,40,25,.85),inset 0 0 30px rgba(255,40,25,.5)"></div></div>
<div class="t scr" id="b1" style="top:1430px;font-size:64px"></div><div class="t scr" id="b0" style="top:1430px;font-size:60px"></div></div>
<div id="c" class="sc"><img id="sC" class="bg" src="shop.png" style="filter:brightness(.42) blur(7px)"><div class="t s scr" id="c0" style="top:300px;font-size:66px"></div><div class="t k r scr" id="c1" style="top:390px;font-size:104px"></div>
<div class="t k scr" id="c2" style="top:680px;font-size:104px"></div><div class="t k scr" id="c3" style="top:860px;font-size:104px"></div><div class="t k scr" id="c4" style="top:1040px;font-size:104px"></div><div class="t s scr" id="c5" style="top:1330px;font-size:54px;color:#ffd9a0"></div></div>
<div id="d" class="sc"><img id="wD" class="bg" src="white.png"><div class="t s" id="d0" style="top:300px;font-size:68px;color:#26211c"></div><div class="t k r" id="d1" style="top:370px;font-size:430px;line-height:1.15"></div><div class="t k" id="d2" style="top:850px;font-size:120px;color:#1d1916"></div><div class="t s" id="d3" style="top:1090px;font-size:66px;color:#26211c;line-height:1.5"></div></div>
<div id="e" class="sc"><img id="sE" class="bg" src="shop.png"><div class="t s scr" id="e0" style="top:300px;font-size:64px"></div><div class="t k r scr" id="e1" style="top:470px;font-size:250px;line-height:1.2"></div><div class="t scr" id="e2" style="top:800px;font-size:72px"></div></div>
<div id="g" class="sc" style="background:radial-gradient(circle at 50% 42%,#1c1816,#070605 75%)"><img id="mG" src="smoke2.png"><div class="t s" id="g0" style="top:300px;font-size:62px"></div><div class="t k r" id="g1" style="top:360px;font-size:300px;line-height:1.2"></div><div class="t k" id="g2" style="top:720px;font-size:92px"></div><div class="t s" id="g3" style="top:920px;font-size:54px;line-height:1.55"></div><div class="t" id="g4" style="top:1270px;font-size:62px;color:#ffd9a0;line-height:1.45"></div></div>
<img id="dust" class="bg" src="dust.png"><div id="half" class="f"></div><div id="vig" class="f"></div><div id="grain" class="f"></div><div id="fl" class="f" style="background:#fff3dc"></div>
<div id="foot" class="t">ACCOUNTINNO</div><div id="src" class="t"></div>
<script>'''+js0+'''
const SC=[['a',0,4.6],['b',4.6,10],['c',10,15.5],['d',15.5,20.2],['e',20.2,24.4],['g',24.4,32]];
words('a1','فروشگاه زنجیره‌ای تسکو، حدود',-1);words('a2','۲۵۰',-1);words('a3','میلیون پوند',.25,.18);words('a4','بیشتر از واقع، سود اعلام کرد!',1.3,.16);
words('b0','تأمین‌کننده ۱۰۰ میلیون تخفیف می‌ده',5.1,.1);words('b1','تا امروز فقط *۲ *ماه گذشته',7.4,.14);
words('c0','از این ۱۰۰ میلیون،',10.05,.1);words('c1','امروز چقدرش سوده؟',10.35,.14);words('c2','۱. همه‌ش',11.4,.12);words('c3','۲. فقط ۲۰',11.8,.12);words('c4','۳. هیچی',12.2,.12);words('c5','حدس بزن، بعد برو استوری بعدی',13,.08);
words('d0','جواب، گزینه‌ی ۲:',14);words('d1','۲۰',14);words('d2','میلیون تومان',15.7,.15);words('d3','سهمِ همون ۲ ماهی که گذشته|۸۰ تای بقیه، مالِ ۸ ماهِ بعده',16.6,.1);
words('e0','ولی تسکو این تخفیف‌ها رو',20.3,.1);words('e1','زودتر',20.9,.1,1);words('e2','از موعد، درآمد ثبت کرد',21.6,.13);
words('g0','آخرش؟ جریمه‌ی',24.45,.12);words('g1','۱۲۹',24.8,.1,1);words('g2','میلیون پوند',25.3,.15);words('g3','شرکت مسئولیت رو پذیرفت|سه مدیرِ متهم، تبرئه شدن',26.2,.09);words('g4','شرکت شما تخفیف تأمین‌کننده رو|کِی ثبت می‌کنه؟ همین‌جا بنویس',27.8,.08);
window.R=t=>{for(const[i,a,b]of SC)$(i).style.visibility=t>=a&&t<b?'visible':'hidden';
 const cut=SC.find(s=>t>=s[1]&&t<s[2])||SC[5],u=t-cut[1],id=cut[0],lite=id=='d';
 $('fl').style.opacity=cut[1]&&id!='d'&&u<.2?.5*(1-u/.2):0;
 $('foot').style.color=$('src').style.color=lite?'#3a332b':'#f4ecdc';$('vig').style.opacity=lite?.35:1;$('foot').style.opacity=$('src').style.opacity=lite?1:.8;
 $('src').textContent=id=='b'||id=='c'||id=='d'?'مثال فرضی · فروش هر ماه برابر و شرط قرارداد برقراره':'پرونده‌ی واقعی، ۲۰۱۴ · منبع: ناظر مالی (FCA) و اداره‌ی تقلب (SFO) بریتانیا';
 const n=Math.floor(t*12);$('grain').style.backgroundPosition=`${(n*137)%540}px ${(n*211)%960}px`;$('dust').style.transform=`translate(${Math.sin(t*.7)*18}px,${-t*9%40}px) scale(${n%2?1.05:-1.05},1.05)`;$('dust').style.opacity=lite?0:.35;
 document.body.style.filter=`brightness(${1+.025*Math.sin(n*2.3)})`;
 for(const[e,s,m,i]of W){const p=eo((t-s)/.5);e.style.opacity=p;if(m){e.style.transform=`scale(${1+(1-p)*.9}) rotate(${(1-p)*-5}deg)`;e.style.filter=p<1?`blur(${(1-p)*22}px)`:'none'}else{e.style.transform=`translate(${(1-p)*(i%2?-50:50)}px,${(1-p)*30}px) rotate(${(1-p)*(i%2?9:-9)}deg)`;e.style.filter=p<1?`blur(${(1-p)*13}px)`:'none'}}
 $('sA').style.transform=`scale(${1.02+t*.05})`;$('sC').style.transform=`scale(${1.3-(t-10)*.015})`;$('sE').style.transform=`scale(${1.35-(t-20.2)*.07})`;$('wD').style.transform=`scale(${1.02+Math.max(0,t-15.5)*.012})`;
 {const u=t-4.6,q=u-.1,d=eo(q/.55);$('wB').style.transform=`scale(${1.12+u*.02})`;$('wB').style.filter='blur(6px)';$('zB').style.transform=`translateY(${-1700*(1-d)}px) rotate(${q>0?7*Math.exp(-q*1.6)*Math.cos(q*5.2):0}deg) scale(${1+u*.008})`;$('fB').style.filter='drop-shadow(0 46px 34px rgba(0,0,0,.75)) brightness(.9)';$('b0').style.opacity=1-cl((t-7)/.3);const p=ei((u-2.6)/.6);$('hB').style.opacity=p;$('hB').style.clipPath=`inset(-80px -80px -80px ${(1-p)*130-15}%)`}
 {const u=t-24.4;$('mG').style.cssText=`left:${-300+u*40}px;top:700px;width:1700px;opacity:.3`}
};R(0)</script></body></html>'''
open('p.html','w').write(html)
