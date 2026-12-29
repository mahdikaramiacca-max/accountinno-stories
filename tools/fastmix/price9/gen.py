import json
src=open('../dt/gen.py').read(); src=src.replace("open('seg.json')","open('../dt/seg.json')").replace("open('fx.json','w')","open('/dev/null','w')").replace("open('p.html','w')","open('/dev/null','w')").replace("print(SC)","")
src=src.replace("open('../alt/gen.py')","open('../alt/gen.py')"); ns={}; exec(src,ns); css=ns['css']; js0=ns['js']; grid=ns['grid']; beam=ns['beam']
css+='''.tag{position:absolute;top:-60px;width:270px;transform-origin:50% 0}.tag s{display:block;width:5px;height:640px;margin:0 auto;background:#cdbb9a;opacity:.45}.tag div{position:relative;height:380px;border-radius:40px 40px 22px 22px;color:#1b1512;text-align:center;font-weight:900;font-size:150px;line-height:1.1;padding-top:104px;box-shadow:0 34px 60px rgba(0,0,0,.6)}.tag div:before{content:"";position:absolute;left:50%;top:28px;margin-left:-22px;width:44px;height:44px;border-radius:50%;background:#1a0d0b;box-shadow:inset 0 0 0 6px #b99a62}.tag small{display:block;font-size:46px;font-weight:700}
.tb{position:absolute;left:90px;width:900px;height:200px;background:#fff;border-radius:34px;box-shadow:0 18px 40px rgba(0,0,0,.13);color:#141414;font-weight:900;font-size:62px;line-height:200px;padding:0 50px}.tb span{position:absolute;left:60px;direction:ltr;font-size:84px}
.cb{position:absolute;bottom:760px;width:220px;border-radius:26px 26px 0 0;transform-origin:50% 100%}.cd{position:absolute;left:80px;width:920px;background:#fff;border-radius:40px;box-shadow:0 24px 60px rgba(0,0,0,.16);color:#141414;padding:32px 46px;text-align:center}.cd b{display:block;font-weight:900;font-size:58px;line-height:1.4}.cd i{font-style:normal;font-weight:600;font-size:43px;color:#555;line-height:1.5}.lb{position:absolute;width:260px;text-align:center;font-weight:900}'''
W=[];SC=[];E=[];body=''
def T(i,y,s,c='',st=''): return f'<div class="t {c}" id="{i}" style="top:{y}px;font-size:{s}px;{st}"></div>'
def sc(i,a,b,h,c='',bg=''):
    global body; SC.append([i,a,b]); body+=f'<div id="{i}" class="sc {c}" style="background:{bg}">{h}</div>'
def w(i,t,s,d=.13,m=0): W.append([i,t,s,d,m])
def fx(*a): E.append(a)
wine='radial-gradient(ellipse at 50% 40%,#5a1a17,#270a09 60%,#0f0403)'
tags=''.join(f'<div class="tag" id="g{i}" style="left:{x}px"><s></s><div style="background:{c}">{p}<small>دلار</small></div></div>' for i,(x,p,c) in enumerate([(745,'۳۴','#f0e6d2'),(405,'۳۹','#f0e6d2'),(65,'۴۴','#f0e6d2')]))
sc('a',0,7,beam+tags+T('a1',265,96)+T('a2',1130,100,'o')+T('a3',1290,56,'s'),'',wine)
w('a1','یه لباس، سه تا قیمت',-2);w('a2','کدوم بیشتر فروخت؟',-2);w('a3','یه آزمایش واقعی توی آمریکا',2.2)
sc('b',7,14,T('b0',290,92)+'<div class="cd" id="b1" style="top:480px"><b>همون لباس، همون عکس</b><i>توی کاتالوگ یه فروشگاه لباس</i></div><div class="cd" id="b2" style="top:760px"><b>فقط قیمت فرق داشت</b><i>هر گروه مشتری، یه نسخه گرفت</i></div>'+T('b3',1120,84,'','color:#c8140f')+T('b4',1290,58,'s'),'lite','#eceeed')
w('b0','چطور امتحان کردن؟',7);fx('b1',7.7,'in');fx('b2',9.3,'in');w('b3','۳۴، ۳۹ یا ۴۴؟',11,.2,1);w('b4','حدس بزن، بعد برو بعدی',12)
bars=''
for i,(x,p,n,c) in enumerate([(770,'۳۴','۱۶','#8a8a88'),(430,'۳۹','۲۱','#c8140f'),(90,'۴۴','۱۷','#8a8a88')]):
    h=[16,21,17][i]*19; bars+=f'<div class="cb" id="c{i}" style="left:{x}px;height:{h}px;background:{c}"></div><div class="lb" id="n{i}" style="left:{x-20}px;bottom:{760+h+8}px;font-size:104px;color:{c}">{n}</div><div class="lb" style="left:{x-20}px;top:1172px;font-size:54px">{p} دلار</div>'
sc('c',14,21.5,grid+T('c9',265,150,'','color:#c8140f')+T('c8',470,56,'s')+bars+T('c7',1290,66),'lite','#cfcfcd')
w('c9','۳۹ برد!',10);w('c8','تعداد فروش از هر قیمت',10)
for i,t in enumerate([14.5,15.9,15.2]): fx(f'c{i}',t,'grow'); fx(f'n{i}',t+.45,'pop')
w('c7','۵ دلار گرون‌تر، ۵ تا بیشتر!',18,.16)
sc('d',21.5,28,T('d1',300,96)+'<div class="big" id="d2" style="left:0;right:0;text-align:center;top:430px;font-size:520px">۹</div>'+T('d3',1090,72,'','line-height:1.5;color:#141414'),'poster lite','#d8d2c5')
w('d1','چرا؟',21.6);fx('d2',22,'slam');w('d3','احتمالاً مغزمون ۹ رو|نشونه‌ی تخفیف می‌بینه',23,.15)
sc('e',28,34,T('e1',330,96)+'<div class="cd" id="e2" style="top:560px"><b>همیشه این‌قدر قوی نیست</b><i>توی آزمایش بزرگ‌ترشون، فروش فقط حدود ۷٪ بیشتر شد</i></div>'+T('e3',960,84,'','color:#c8140f;line-height:1.5'),'lite','#eceeed')
w('e1','ولی زود ذوق نکن',28);fx('e2',28.9,'in');w('e3','حالا یه حسابدار|این رو ببینه…',31.2,.18)
sc('f',34,39,beam+T('f1',420,88,'s')+T('f2',570,150,'o')+T('f3',850,88),'','radial-gradient(ellipse at 48% 48%,#0b2226,#03100f 60%,#010607)')
w('f1','۱ تومن تخفیف دادی؟',-2);w('f2','نه! ۵٪ سودت',-2);w('f3','رو بخشیدی',35.2,.25)
rows=[('قیمت','۱۰۰ ← ۹۹'),('هزینه‌ی هر عدد','۸۰ ← ۸۰'),('سود هر عدد','۲۰ ← ۱۹')]
sc('g',39,47,T('g8',270,84)+''.join(f'<div class="tb" id="t{i}" style="top:{470+i*235}px;{"background:#c8140f;color:#fff" if i==2 else ""}">{a}<span>{b.split(" ← ")[0]} → {b.split(" ← ")[1]}</span></div>' for i,(a,b) in enumerate(rows))+T('g9',1210,72,'','line-height:1.5'),'lite','#eceeed')
w('g8','۱۰۰ رو کردی ۹۹',39.1,.2);[fx(f't{i}',39.9+i*1.2,'in') for i in range(3)];w('g9','قیمت ۱٪ کم شد|سودت ۵٪',44,.2)
sc('h',47,52.5,T('h1',330,84,'s')+'<div class="big" id="h2" style="left:0;right:0;text-align:center;top:480px;font-size:460px">۵٪</div>'+T('h3',1010,96,'','color:#141414')+T('h4',1160,72,'s','color:#141414'),'poster lite','#d8d2c5')
w('h1','پس باید حدود',47.1);fx('h2',47.8,'slam');w('h3','بیشتر بفروشی',48.8,.2);w('h4','تا تازه سر به سر بشی',49.8,.16)
sc('i',52.5,61,T('i1',300,62,'','line-height:1.5')+T('i2',640,92,'o','line-height:1.4')+'<div class="pill" id="i3" style="left:90px;width:430px;top:1010px;background:#c8140f;border-color:#ff9a90;color:#fff">نه بابا!</div><div class="pill" id="i4" style="left:560px;width:430px;top:1010px;background:#1fc97a;border-color:#aaffd6;color:#02170e">آره 😅</div>'+T('i5',1260,54,'s'),'','#080808')
w('i1','۹ جادو نیست|اول حاشیه‌ی فروشت رو حساب کن',52.6,.12);w('i2','خودت موقع خرید|گول ۹ رو می‌خوری؟',55.2,.18);fx('i3',57.4,'pop');fx('i4',57,'pop');w('i5','همین‌جا جواب بده',58.4,.15)
ST=[0,14,34]
body+='''<div id="film"></div><div class="fm" style="top:62px;left:90px">ACCOUNTINNO 400</div><div class="fm" id="pg" style="top:62px;right:90px"></div><div id="src"></div><div class="f" id="gn" style="background:url(grain.png);mix-blend-mode:overlay;opacity:.4"></div><div class="f" id="fl" style="background:#fff"></div>'''
js=js0[:js0.index('const W=[]')]+'const SC='+json.dumps(SC)+',WW='+json.dumps(W,ensure_ascii=False)+',FX='+json.dumps(E)+',ST='+json.dumps(ST)+''',W=[];WW.forEach(([id,x,s,d,m])=>{const e=$(id);let k=0;e.innerHTML=x.split('|').map(l=>l.split(' ').map(w=>`<span class="w1">${w}</span>`).join(' ')).join('<br>');[...e.querySelectorAll('.w1')].forEach(n=>W.push([n,s+k++*d,m,k]))});
window.R=t=>{t+=1e-6;for(const[i,a,b]of SC)$(i).style.visibility=t>=a&&t<b?'visible':'hidden';const cut=SC.find(s=>t>=s[1]&&t<s[2])||SC[SC.length-1],id=cut[0],u=t-cut[1];
 for(const[e,s,m,i]of W){const p=eo((t-s)/.5);e.style.opacity=p;e.style.transform=m?`scale(${1+(1-p)*1.1}) rotate(${(1-p)*-6}deg)`:`translateY(${(1-p)*60}px) rotate(${(1-p)*(i%2?7:-7)}deg)`;e.style.filter=p<1?`blur(${(1-p)*(m?22:12)}px)`:'none'}
 for(const[i,s,k]of FX){const e=$(i);if(k=='slam'){const p=eo((t-s)/.35);e.style.opacity=p;e.style.transform=`scale(${1+(1-p)*.8},${(1+(1-p)*.8)*1.08})`;e.style.filter=p<1?`blur(${(1-p)*18}px)`:'none'}else if(k=='grow'){e.style.transform=`scaleY(${bk((t-s)/.7)*(t>s)})`}else{const p=(t-s)/.5,q=bk(p);e.style.opacity=cl(p*3);e.style.transform=k=='in'?`translateY(${(1-q)*220}px) scale(${.9+.1*q})`:`scale(${.4+.6*q})`}}
 [0,1,2].forEach(k=>$('g'+k).style.transform=`rotate(${(2.2*Math.exp(-t*.18)+1.1)*Math.sin(t*2.1+k*.9)}deg)`);
 const dk=['a','f','i'].includes(id);$('film').style.opacity=dk?1:0;document.querySelectorAll('.fm').forEach(n=>n.style.color=dk?'rgba(255,190,90,.75)':'rgba(0,0,0,.45)');$('pg').textContent=ST.filter(x=>x<=t).length+' / 3';
 $('src').style.color=dk?'rgba(243,234,217,.8)':'rgba(20,20,20,.72)';$('src').textContent=t<34?'آزمایش واقعی · منبع: Anderson و Simester، سال ۲۰۰۳':'مثال فرضی · فروش کالا با ۲۰٪ حاشیه‌ی فروش';
 const n=Math.floor(t*12);$('gn').style.backgroundPosition=`${(n*137)%540}px ${(n*211)%960}px`;$('fl').style.opacity=u<.13&&!ST.some(x=>Math.abs(x-cut[1])<.01)?.4*(1-u/.13):0;
};R(0)'''
json.dump({'fx':E,'sc':SC,'st':ST+[61]},open('fx.json','w'))
open('p.html','w').write('<!DOCTYPE html><meta charset=utf-8><style>'+css+'</style><body>'+body+'<script>'+js+'</script></body>')
