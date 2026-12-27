src=open('../alt/gen.py').read(); src=src.replace("open('p.html','w')","OUT=open('/dev/null','w')")
ns={}; exec(src,ns); css,js0,slam,docs,ecg=[ns[k] for k in('css','js0','slam','docs','ecg')]
css+='''.blk{position:absolute;width:150px;height:150px;border-radius:24px;background:#1c8f58}.col{position:absolute;top:640px;width:420px;height:520px;border-radius:44px;text-align:center;color:#fff;font-weight:900;font-size:62px;padding-top:46px}.col b{display:block;font-size:230px;line-height:1.25}
.bar{position:absolute;left:90px;width:900px;height:120px;border-radius:60px;background:rgba(0,0,0,.13);overflow:hidden}.bar div{position:absolute;right:0;top:0;bottom:0;background:#c8140f;border-radius:60px}.chip{position:absolute;left:90px;width:900px;top:1290px;background:#141414;color:#fff;border-radius:44px;text-align:center;font-weight:900;font-size:54px;line-height:1.45;padding:34px 30px}
.no{position:absolute;right:80px;top:262px;width:150px;height:150px;border-radius:50%;background:#c8140f;color:#fff;text-align:center;font-weight:900;font-size:92px;line-height:146px}
.tr{position:absolute;left:80px;width:920px;height:128px;background:#fff;border-radius:28px;box-shadow:0 14px 30px rgba(0,0,0,.12);color:#141414;font-weight:900;font-size:46px;line-height:128px;padding:0 40px}.tr span{position:absolute;left:36px;color:#c8140f;direction:ltr;font-size:52px}.tr i{position:absolute;left:215px;font-style:normal;font-weight:600;font-size:40px;color:#666;direction:ltr}
.cd{position:absolute;left:80px;width:920px;background:#fff;border-radius:40px;box-shadow:0 24px 60px rgba(0,0,0,.16);color:#141414;padding:32px 46px}.cd b{display:block;font-weight:900;font-size:58px;line-height:1.4}.cd i{font-style:normal;font-weight:600;font-size:43px;color:#555;line-height:1.5}'''
grid='<div class="f" style="background:linear-gradient(#0002 2px,transparent 2px) 0 0/100% 108px,linear-gradient(90deg,#0002 2px,transparent 2px) 0 0/108px 100%"></div>'
BG={'w':('lite','#eceeed',''),'p':('lite','#d8d2c5',''),'g':('lite','#cfcfcd',grid)}
def T(i,y,s,c='',st=''): return f'<div class="t {c}" id="{i}" style="top:{y}px;font-size:{s}px;{st}"></div>'
W=[]; body=''; SC=[]
def scene(i,a,b,html,cls='',bg=''): 
    global body; SC.append([i,a,b]); body+=f'<div id="{i}" class="sc {cls}" style="background:{bg}">{html}</div>'
def w(i,t,b,st=.18,m=0): W.append([i,t,b,st,m])
# --- story 1
scene('a',0,6,f'<div class="f cam">{docs}</div><svg width="1080" height="500" viewBox="0 -300 1080 500" style="position:absolute;top:905px"><path id="ec" d="{ecg}" fill="none" stroke="#ff3a2e" stroke-width="9" stroke-linejoin="round" style="filter:drop-shadow(0 0 16px #ff2a20)"/></svg>'+T('a1',275,68,'s')+T('a2',365,126,'o'),'','radial-gradient(ellipse at 48% 52%,#0b2226,#03100f 60%,#010607)')
w('a1','این شرکت سود داره،',-2);w('a2','ولی داره می‌میره؟',-2)
scene('b',6,14,T('b1',330,74,'s')+T('b2',430,300,'','color:#1c8f58;line-height:1.2')+T('b3',790,74,'s')+T('b4',1000,74,'s')+T('b5',1090,300,'','color:#c8140f;line-height:1.2')+T('b6',1440,60,'s'),'lite','#eceeed')
w('b1','پارسال سود عملیاتیش شد',6);w('b2','۴۰',6.8,.1,1);w('b3','میلیارد تومان',7.4);w('b4','ولی بدهیش رو ببین',9.4);w('b5','۷۰۰',10.6,.1,1);w('b6','میلیارد تومان',11.2)
blk=''.join(f'<div class="blk" id="k{i}" style="left:{840-(i%5)*175}px;top:{720+(i//5)*185}px"></div>' for i in range(10))
scene('c',14,24,grid+T('c1',330,78,'s')+T('c2',440,92)+blk+T('c3',1150,92,'','color:#c8140f')+T('c4',1300,60,'s'),'lite','#cfcfcd')
w('c1','کل دارایی: ۱٬۰۰۰ میلیارد',14);w('c2','از هر ۱۰ تومن دارایی',15.2);w('c3','۷ تومنش مالِ طلبکاره',19,.2);w('c4','فقط ۳ تومنش مالِ صاحب شرکته',20.8,.16)
scene('d',24,31,T('d1',480,84,'s')+T('d2',620,190,'o')+T('d3',960,78,'','line-height:1.6'),'','#080808')
w('d1','پس فقط به سود نگاه نکن',24);w('d2','نشونه‌ها',25.6,.2,1);w('d3','از کجا بفهمیم|یه شرکت داره زمین می‌خوره؟',26.8,.16)
# --- story 2
scene('e',31,38,'<div class="ph" style="left:80px;top:960px;width:360px;height:300px"><img src="tower.png"></div>'+T('e1',270,66,'s','color:#141414')+'<div class="big" id="p1" style="left:0;right:0;text-align:center;top:380px;font-size:420px">۱۹۶۸</div>'+T('e2',840,72,'','color:#141414')+T('e3',990,62,'s','color:#141414;left:470px;right:60px;line-height:1.6'),'poster')
w('e1','یه استاد دانشگاه نیویورک،',29);w('e2','به اسم ادوارد آلتمن',32.2);w('e3','رفت سراغ|۶۶ شرکت واقعی|تولیدی',33.6,.2)
scene('f',38,46,T('f1',300,80)+'<div class="col" id="o1" style="right:90px;background:#c8140f">ورشکسته<b>۳۳</b>شرکت</div><div class="col" id="o2" style="left:90px;background:#1c8f58">سالم<b>۳۳</b>شرکت</div>'+T('f2',1250,76,'','line-height:1.5'),'lite','#eceeed')
w('f1','گذاشتشون کنار هم',38);w('f2','پرسید: فرقشون|توی چه عددهاییه؟',41.4)
scene('g',46,52,T('g1',360,76,'s')+T('g2',470,430,'','line-height:1.15')+T('g3',1000,150)+T('g4',1230,58,'s'),'gr')
w('g1','جواب رسید به',46);w('g2','۵',46.8,.1,1);w('g3','نشونه',47.6,.1,1);w('g4','که هر کدوم یه نسبت مالیه',48.8)
rc=''.join(f'<div class="tr" id="u{i}" style="top:{620+i*150}px">{a}<i>ضریب {b}</i><span>{c}</span></div>' for i,(a,b,c) in enumerate([('ریاضی','۴','۱۸'),('ادبیات','۲','۱۵'),('ورزش','۱','۲۰')]))
scene('h',52,62,T('h1',290,100)+T('h2',440,60,'s')+rc+T('h3',1130,72,'','line-height:1.55;color:#c8140f')+T('h4',1390,58,'s'),'lite','#eceeed')
w('h1','درست مثل معدل',52);w('h2','هر درس یه ضریب داره، نه؟',53);w('h3','اینجا هم هر نشونه|ضریب خودش رو داره',56.6);w('h4','جمعشون می‌شه نمره‌ی Z شرکت',58.8,.15)
# --- signs
S=[('j1',62,71,'p',1,'پول دم دست','سرمایه در گردش','اگه همه‌ی بدهی‌های نزدیک رو بده،|چقدر براش می‌مونه؟','۵۰','از ۱٬۰۰۰ میلیارد دارایی',5,'فقط ۵ درصد. یه فروش بد، قسطش عقب می‌افته'),
('j2',71,80,'w',2,'پس‌انداز','سود انباشته','از سودِ سال‌های قبل،|چقدرش تو شرکت مونده؟','۱۰۰','از ۱٬۰۰۰ میلیارد دارایی',10,'۱۰ درصد. برای روز مبادا کم پس‌انداز کرده'),
('j3',80,89,'g',3,'زورِ سودسازی','سود عملیاتی','دارایی‌هاش سالی|چقدر سود می‌سازن؟','۴۰','از ۱٬۰۰۰ میلیارد دارایی',4,'هر ۱۰۰ تومن دارایی، فقط ۴ تومن سود'),
('j4',89,98,'p',4,'اعتماد بازار','ارزش سهام در برابر بدهی','کل سهامش تو بورس|چند می‌ارزه؟','۳۰۰','در برابر ۷۰۰ میلیارد بدهی',43,'بدهیش بیشتر از ارزش کل سهامشه'),
('j5',98,107,'w',5,'سرعتِ کار','فروش','دارایی‌هاش سالی|چقدر فروش میارن؟','۹۰۰','از ۱٬۰۰۰ میلیارد دارایی',90,'این یکی بد نیست. دارایی‌ها بیکار نیستن')]
for i,a,b,bg,n,t,te,q,v,of,pc,ch in S:
    c,col,ex=BG[bg]; st=a-2 if i in('j1','j4') else a
    scene(i,a,b,ex+f'<div class="no">{"۰۱۲۳۴۵"[n]}</div>'+T(i+'a',250,100,'','right:260px;left:60px;text-align:right')+T(i+'b',380,46,'s','right:260px;left:60px;text-align:right;color:#666')+T(i+'c',500,63,'','line-height:1.5')+T(i+'d',740,240,'','line-height:1.15;color:#c8140f')+T(i+'e',1020,52,'s')+f'<div class="bar" style="top:1125px"><div id="{i}f" style="{"background:#1c8f58" if n==5 else ""}"></div></div><div class="chip" id="{i}g" style="{"background:#1c8f58" if n==5 else ""}">{ch}</div>',c,col)
    w(i+'a',t,st);w(i+'b','اسم فنی: '+te,st);w(i+'c',q,st+.6 if st==a else st,.12);w(i+'d',v,a+2.8,.1,1);w(i+'e',of,a+3.4,.1)
# --- table
RR=[('پول دم دست','۰٫۰۵ × ۱٫۲','۰٫۰۶'),('پس‌انداز','۰٫۱۰ × ۱٫۴','۰٫۱۴'),('سودسازی','۰٫۰۴ × ۳٫۳','۰٫۱۳'),('اعتماد بازار','۰٫۴۳ × ۰٫۶','۰٫۲۶'),('سرعت کار','۰٫۹۰ × ۱٫۰','۰٫۹۰')]
scene('m',107,118,T('m1',270,78)+T('m2',385,50,'s')+''.join(f'<div class="tr" id="v{i}" style="top:{500+i*146}px">{a}<i>{b}</i><span>{c}</span></div>' for i,(a,b,c) in enumerate(RR))+'<div class="t" id="mm" style="top:1270px;font-size:170px;line-height:1.3">Z = <span id="sum" style="color:#c8140f"></span></div>','lite','#eceeed')
w('m1','حالا هر عدد ضربدر ضریبش',107,.12);w('m2','ضریب‌ها رو خود آلتمن حساب کرده',108.4,.1)
scene('n',118,126,T('n1',290,70,'s')+T('n2',375,118)+''.join(f'<div class="pill" id="l{k+1}" style="top:{700+k*210}px">{t}</div>' for k,t in enumerate(['۱. سالم','۲. خاکستری','۳. خطر']))+T('n3',1385,54,'s','color:#ffc48f'),'gr')
w('n1','نمره‌ش شد ۱٫۴۹',118);w('n2','حالش چطوره؟',118.6,.3,1);w('n3','حدس بزن، بعد برو استوری بعدی',122,.12)
# --- story 5
scene('q',126,131,'<svg width="1080" height="500" viewBox="0 -300 1080 500" style="position:absolute;top:960px"><path id="fl1" d="M-40 0 H200 l18 26 l34 -230 l38 330 l26 -126 H1140" fill="none" stroke="#ff5a4c" stroke-width="9" style="filter:drop-shadow(0 0 16px #ff2a20)"/></svg>'+T('q1',330,74,'s')+T('q2',420,400,'','line-height:1.25')+T('q3',960,78),'red')
w('q1','جواب، گزینه‌ی ۳:',120);w('q2','خطر',120,.1,1);w('q3','با اینکه هنوز سود داره!',127.4,.2)
scene('r',131,140,grid+T('r1',330,96)+'<div id="z1" class="zn" style="left:90px;width:407px;background:#c8140f">خطر</div><div id="z2" class="zn" style="left:497px;width:266px;background:#8a8a88">خاکستری</div><div id="z3" class="zn" style="left:763px;width:227px;background:#1c8f58">سالم</div><div class="t" style="left:417px;width:160px;right:auto;top:1010px;font-size:58px">۱٫۸۱</div><div class="t" style="left:683px;width:160px;right:auto;top:1010px;font-size:58px">۲٫۹۹</div><div id="mk" style="position:absolute;width:220px;text-align:center;top:560px;font-weight:900;font-size:86px;color:#141414;line-height:1.2">۱٫۴۹<div style="width:0;height:0;margin:6px auto 0;border:34px solid transparent;border-top:52px solid #141414"></div></div>'+T('r2',1160,60,'s','line-height:1.75'),'lite','#cfcfcd')
w('r1','نمره رو چطور بخونیم؟',131);w('r2','زیر ۱٫۸۱: شبیه ورشکسته‌هاست|بین این دو: معلوم نیست|بالای ۲٫۹۹: شبیه سالم‌هاست',134.4,.14)
scene('s',140,151,T('s1',270,90)+''.join(f'<div class="cd" id="c{i+5}" style="top:{470+i*285}px"><b>{a}</b><i>{b}</i></div>' for i,(a,b) in enumerate([('سودش کمه','هر ۱۰۰ تومن دارایی، فقط ۴ تومن سود'),('پس‌اندازش کمه','یه سال بد رو سخت دووم میاره'),('بدهیش سنگینه','بیشتر از ارزش کل سهامش')]))+T('s2',1370,62,'','color:#c8140f'),'lite','#d8d2c5')
w('s1','چرا خطر؟',140);w('s2','سود داره، ولی جون نداره',147.4,.2)
scene('t',151,159,T('t1',360,100)+'<div class="cd" id="c8" style="top:600px"><b>هشداره، نه حکم</b><i>در آزمون اولیه، دو سال قبل از ورشکستگی ۷۲٪ دقت داشت</i></div><div class="cd" id="c9" style="top:930px"><b>برای شرکت ایرانی احتیاط کن</b><i>با شرکت‌های تولیدی آمریکایی ساخته شده</i></div>','lite','#eceeed')
w('t1','ولی حواست باشه',151)
scene('y',159,169,T('y1',330,64,'s')+T('y2',440,82,'','line-height:1.5')+T('y3',830,72,'s')+T('y4',930,230,'o','line-height:1.3')+T('y5',1290,70),'','#080808')
w('y1','خلاصه‌ی ماجرا:',159);w('y2','سود می‌گه امسال چطور بود|Z می‌گه چقدر جون داره',160,.16);w('y3','به نظرت شرکت خودت کجاست؟',163.6,.14);w('y4','۱، ۲ یا ۳',165,.2,1);w('y5','همین‌جا جواب بده',166.4,.2)
body+='''<svg id="cur" width="110" height="110" viewBox="0 0 24 24" style="position:absolute"><path d="M5 2l14 11-6.2.7 3.4 6.7-2.7 1.3-3.4-6.8L5 19z" fill="#fff" stroke="#000" stroke-width="1.2"/></svg><div id="film"></div><div class="fm" style="top:62px;left:90px">ACCOUNTINNO 400</div><div class="fm" id="pg" style="top:62px;right:90px"></div><div id="src"></div><div class="f" id="gn" style="background:url(grain.png);mix-blend-mode:overlay;opacity:.4"></div><div class="f" id="fl" style="background:#fff"></div>'''
import json
js0=js0[:js0.index('const W=[]')]+'''const W=[];function words(id,x,b,st,m){const e=$(id);let i=0;e.innerHTML=x.split('|').map(l=>l.split(' ').map(w=>`<span class="w1">${w}</span>`).join(' ')).join('<br>');[...e.querySelectorAll('.w1')].forEach(n=>{W.push([n,b+i*st,m,i]);i++})}
'''
js=js0+'const SC='+json.dumps(SC)+',WW='+json.dumps(W,ensure_ascii=False)+',SG='+json.dumps([[s[0],s[1],s[10]] for s in S])+',ST=[0,31,62,89,126,169];WW.forEach(a=>words(...a));'+slam+'''
const V=[.06,.14,.13,.26,.90],fa=s=>String(s).replace('.','٫').replace(/\\d/g,d=>'۰۱۲۳۴۵۶۷۸۹'[d]);const E=$('ec'),EL=E.getTotalLength(),F1=$('fl1'),FL=F1.getTotalLength();
const inn=(id,b,s,dy=-200)=>{const p=(b-s)/.8,q=bk(p);$(id).style.opacity=cl(p*2.5);$(id).style.transform=`translateY(${(1-q)*dy}px) scale(${.88+.12*q})`};
window.R=t=>{const b=t/B+1e-6;for(const[i,x,y]of SC)$(i).style.visibility=b>=x&&b<y?'visible':'hidden';const cut=SC.find(s=>b>=s[1]&&b<s[2])||SC[SC.length-1],id=cut[0],u=b-cut[1],part=ST.filter(x=>x<=b).length;
 for(const[e,s,m,i]of W){const p=eo((b-s)/.8);e.style.opacity=p;e.style.transform=m?`scale(${1+(1-p)*1.1}) rotate(${(1-p)*-6}deg)`:`translateY(${(1-p)*60}px) rotate(${(1-p)*(i%2?7:-7)}deg)`;e.style.filter=p<1?`blur(${(1-p)*(m?22:12)}px)`:'none'}
 const dark=['a','d','g','n','q','y'].includes(id);$('film').style.opacity=dark?1:0;document.querySelectorAll('.fm').forEach(n=>n.style.color=dark?'rgba(255,190,90,.75)':'rgba(0,0,0,.45)');$('pg').textContent=part+' / 5';
 $('src').style.color=dark?'rgba(243,234,217,.8)':'rgba(20,20,20,.72)';$('src').textContent=['e','f','g','r','t'].includes(id)?'منبع: مقاله‌ی آلتمن، Journal of Finance، سال ۱۹۶۸':id=='h'?'مثال فرضی از یه کارنامه':'شرکت و عددها فرضی‌ان · مدل: آلتمن، ۱۹۶۸';
 const n=Math.floor(t*12);$('gn').style.backgroundPosition=`${(n*137)%540}px ${(n*211)%960}px`;$('fl').style.opacity=u<.22&&!ST.includes(cut[1])?.4*(1-u/.22):0;
 {const c=$('a').querySelector('.cam');c.style.transform=`scale(${1+b*.02}) rotate(${-b*.25}deg)`;E.style.strokeDasharray=EL;E.style.strokeDashoffset=EL*(1-cl(.35+b/5*.8))}
 {const p=ei((b-126)/2.4);F1.style.strokeDasharray=FL;F1.style.strokeDashoffset=FL*(1-(.3+.7*p))}
 for(let k=0;k<10;k++){const p=eo((b-(15.6+k*.14))/.5),r=k<7&&b>18.4+k*.16,e=$('k'+k);e.style.opacity=p;e.style.background=r?'#c8140f':'#1c8f58';e.style.transform=`scale(${.4+.6*p+(r?.12*Math.exp(-(b-18.4-k*.16)*3):0)})`}
 $('p1').style.transform=`scale(${1+(b-31)*.008},${1.1+(b-31)*.008})`;document.querySelectorAll('.ph').forEach(e=>{e.style.transform=`rotate(${-3+(b-31)*.4}deg)`});
 inn('o1',b,39);inn('o2',b,40.2);for(let k=0;k<3;k++)inn('u'+k,b,53.8+k*.7,120);
 for(const[i,s,pc]of SG){const p=ei((b-s-3.4)/1.4);$(i+'f').style.width=pc*p+'%';const q=eo((b-s-5)/.7);$(i+'g').style.opacity=q;$(i+'g').style.transform=`translateY(${(1-q)*70}px)`}
 let S=0;for(let k=0;k<5;k++){inn('v'+k,b,109.2+k*1.1,120);S+=V[k]*ei((b-109.6-k*1.1)/.8)}$('sum').textContent=fa(S.toFixed(2));$('mm').style.opacity=cl((b-109.2)/.4);
 ['l1','l2','l3'].forEach((m,k)=>{const p=eo((b-(119.6+k*.5))/.7);$(m).style.opacity=p;$(m).style.transform=`translateY(${(1-p)*90}px)`});
 const path=[[121,900,1600],[121.8,820,780],[122.8,820,780],[123.4,820,990],[123.8,820,990],[124.3,820,1200],[124.7,820,1200],[125.2,930,1420],[126,930,1420]];let X=900,Y=2100;for(let k=0;k<path.length-1;k++){const[a,x,y]=path[k],[c,x2,y2]=path[k+1];if(b>=a){const p=ei((b-a)/(c-a));X=x+(x2-x)*p;Y=y+(y2-y)*p}}
 $('cur').style.visibility=id=='n'&&b>121?'visible':'hidden';$('cur').style.left=X+'px';$('cur').style.top=Y+'px';['l1','l2','l3'].forEach((m,k)=>{const y=[700,910,1120][k],on=id=='n'&&b>121.5&&Y>y&&Y<y+165;$(m).style.background=on?'rgba(40,190,120,.55)':'rgba(4,30,22,.75)'});
 ['z1','z2','z3'].forEach((m,k)=>{const p=eo((b-(131.6+k*.35))/.7);$(m).style.transform=`scaleX(${p})`;$(m).style.transformOrigin='0 50%'});
 {const p=ei((b-132.8)/1.2),x=990-(990-(90+1.49*225))*p;$('mk').style.left=(x-110)+'px';$('mk').style.opacity=cl((b-132.5)/.3)}
 inn('c5',b,141);inn('c6',b,143);inn('c7',b,145);inn('c8',b,152);inn('c9',b,154.4);
};R(0)'''
open('p.html','w').write('<!DOCTYPE html><meta charset=utf-8><style>'+css+'</style><body>'+body+'<script>'+js+'</script></body>')
