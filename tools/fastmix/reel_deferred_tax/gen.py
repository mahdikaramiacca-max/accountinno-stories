import json
J=json.load(open('seg.json')); S=[round(a,2) for a,_ in J['seg']]; D=J['dur']
src=open('../alt/gen.py').read().replace("open('p.html','w')","open('/dev/null','w')"); ns={}; exec(src,ns); css=ns['css']
css+='''.card{position:absolute;background:#fff;border-radius:40px;box-shadow:0 26px 60px rgba(0,0,0,.18);color:#141414;text-align:center}
.st{position:absolute;border:13px solid #d3180f;color:#d3180f;border-radius:22px;font-weight:900;font-size:120px;line-height:1.35;padding:0 40px;background:rgba(211,24,15,.08)}
.sg{position:absolute;border-radius:26px;color:#fff;font-weight:900;text-align:center}.n{font-weight:900;line-height:1.1}
#sub{position:absolute;left:60px;right:60px;top:1345px;text-align:center;font-weight:900;font-size:58px;line-height:1.75}#sub span{background:#0c0c0c;color:#fff;padding:6px 26px 12px;border-radius:22px;box-decoration-break:clone;-webkit-box-decoration-break:clone}#sub i{font-style:normal}
.srv{position:absolute;width:420px;border-radius:26px;background:#23272b;box-shadow:0 40px 70px rgba(0,0,0,.6);padding:26px}.srv div{height:84px;border-radius:12px;background:#343a40;margin-bottom:16px;position:relative}.srv div:last-child{margin:0}.srv div:before{content:"";position:absolute;left:24px;top:32px;width:210px;height:20px;background:repeating-linear-gradient(90deg,#14171a 0 10px,#343a40 10px 18px)}.srv b{position:absolute;right:26px;top:32px;width:20px;height:20px;border-radius:50%;background:#2fe08a;box-shadow:0 0 16px #2fe08a}.srv b+b{right:62px;background:#ffb13b;box-shadow:0 0 16px #ffb13b}'''
grid='<div class="f" style="background:linear-gradient(#0002 2px,transparent 2px) 0 0/100% 108px,linear-gradient(90deg,#0002 2px,transparent 2px) 0 0/108px 100%"></div>'
beam='<div class="f" style="background:linear-gradient(118deg,transparent 30%,rgba(255,170,90,.28) 44%,transparent 55%,transparent 64%,rgba(255,170,90,.18) 72%,transparent 82%);mix-blend-mode:screen;filter:blur(14px)"></div>'
dark='radial-gradient(ellipse at 48% 48%,#0b2226,#03100f 60%,#010607)'
W=[];SC=[];body=''
def T(i,y,s,c='',st=''): return f'<div class="t {c}" id="{i}" style="top:{y}px;font-size:{s}px;{st}"></div>'
def sc(i,a,b,h,c='',bg=''):
    global body; SC.append([i,a,b]); body+=f'<div id="{i}" class="sc {c}" style="background:{bg}">{h}</div>'
def w(i,t,s,d=.13,m=0): W.append([i,t,s,d,m])
E=[]
def fx(*a): E.append(a)   # id,time,type
inv='<div class="card" id="iv" style="left:240px;top:640px;width:600px;height:620px;border-radius:10px;background:#e9e3d6"><div style="font-weight:900;font-size:62px;margin-top:38px">فاکتور فروش</div><div style="margin:26px 50px;border-top:4px solid #141414"></div><div style="font-weight:600;font-size:40px;line-height:2;color:#444">نرم‌افزار + پشتیبانی</div><div class="n" style="font-size:120px;margin-top:24px">۱٬۲۰۰</div><div style="font-weight:600;font-size:38px">میلیون تومان</div></div>'
sc('a',0,S[1]-.2,beam+inv+'<div class="st" id="s1" style="left:95px;top:1090px">مالیات</div><div class="st" id="s2" style="left:600px;top:740px">مالیات</div>'+beam+T('a1',255,96)+T('a2',385,120,'o'),'',dark)
w('a1','یه فروش',-2);w('a2','دو تا مالیات؟',-2)
b=S[1]-.2;c=S[2]-.2
sc('b',b,c,T('b1',300,74,'s')+'<div class="card" id="bc" style="left:140px;top:460px;width:800px;height:640px"><div style="font-weight:900;font-size:66px;margin-top:60px">قرارداد نرم‌افزار</div><div style="margin:34px 80px;border-top:5px dashed #bbb"></div><div class="n" id="bn" style="font-size:230px;color:#1c8f58"></div><div style="font-weight:600;font-size:54px;margin-top:20px">میلیون تومان</div></div>','lite','#eceeed')
w('b1','یه شرکت نرم‌افزاری',b);fx('bc',b+.3,'in')
d=S[4]-.2
sc('c',c,d,T('c1',290,80)+'<div class="sg" id="c2" style="right:90px;top:480px;width:600px;height:360px;background:#1c8f58"><div style="font-size:58px;margin-top:56px">نرم‌افزار</div><div class="n" style="font-size:170px">۹۰۰</div></div><div class="sg" id="c3" style="left:90px;top:480px;width:280px;height:360px;background:#ef6a2b"><div style="font-size:52px;margin-top:62px">پشتیبانی</div><div class="n" style="font-size:130px;margin-top:14px">۳۰۰</div></div>'+''.join(f'<div class="sg" id="cy{i}" style="right:{90+i*310}px;top:920px;width:280px;height:230px;background:#ef6a2b"><div style="font-size:46px;margin-top:34px">سال {n}</div><div class="n" style="font-size:96px;margin-top:8px">۱۰۰</div></div>' for i,n in enumerate(['اول','دوم','سوم'])),'lite','#d8d2c5')
w('c1','۱٬۲۰۰ از چی ساخته شده؟',c);fx('c2',c+.2,'in');fx('c3',c+1.4,'in');[fx(f'cy{i}',S[3]+.15+i*.35,'pop') for i in range(3)]
e=S[6]-.15
sc('d',d,e,grid+T('d1',290,86)+'<div class="card" id="d2" style="right:90px;top:460px;width:520px;height:560px;background:#1c8f58;color:#fff"><div style="font-weight:900;font-size:62px;margin-top:50px">امسال</div><div style="font-weight:600;font-size:46px;margin-top:26px">۹۰۰ + ۱۰۰</div><div class="n" style="font-size:165px;margin-top:22px">۱٬۰۰۰</div><div style="font-weight:600;font-size:44px;margin-top:12px">درآمد</div></div><div class="card" id="d3" style="left:90px;top:460px;width:340px;height:265px;background:#b9b9b6"><div style="font-weight:900;font-size:48px;margin-top:34px">سال دوم</div><div class="n" style="font-size:120px;margin-top:12px">۱۰۰</div></div><div class="card" id="d4" style="left:90px;top:755px;width:340px;height:265px;background:#b9b9b6"><div style="font-weight:900;font-size:48px;margin-top:34px">سال سوم</div><div class="n" style="font-size:120px;margin-top:12px">۱۰۰</div></div>'+T('d5',1090,74,'','color:#c8140f'),'lite','#cfcfcd')
w('d1','نگاه حسابداری',d);fx('d2',S[4]+1,'in');fx('d3',S[5]+.1,'in');fx('d4',S[5]+.5,'in');w('d5','۲۰۰ تا هنوز درآمد نیست',S[5]+.8,.12)
f=S[8]-.2
sc('e',e,f,T('e1',280,100)+T('e2',440,150,'','color:#fff')+'<div class="big" id="e3" style="left:0;right:0;text-align:center;top:700px;font-size:330px;color:#fff">۱٬۲۰۰</div>'+T('e4',1130,80,'s'),'red')
w('e1','نگاه مالیات',e);w('e2','فاکتور زدی؟',S[7],.2,1);fx('e3',S[7]+1,'slam');w('e4','کلش درآمد امساله!',S[7]+1.8)
g=S[12]-.25
sc('g',f,g,T('g1',270,84)+'<div class="n t" id="g2" style="top:410px;font-size:230px">۲۰۰</div>'+T('g3',690,96,'','color:#ffc48f')+'<div class="n t" id="g4" style="top:830px;font-size:300px;color:#5dffb0">۵۰</div><div class="pill" id="g5" style="left:110px;width:860px;top:1165px;height:140px;line-height:128px;font-size:62px;background:#1fc97a;color:#02170e;border-color:#aaffd6">دارایی مالیات انتقالی</div>','gr')
w('g1','مالیاتش رو زودتر دادی',f+.2);fx('g2',f+.6,'slam');w('g3','× ۲۵٪ =',S[10]);fx('g4',S[10]+.95,'slam');fx('g5',S[11]+.2,'in')
h=S[13]-.2
sc('h',g,h,beam+T('h1',270,110)+'<div class="srv" id="h2" style="left:330px;top:520px">'+'<div><b></b><b></b></div>'*5+'</div>'+T('h3',1130,120,'o'),'',dark)
w('h1','حالا برعکسش',g+.1,.25);fx('h2',S[12]+1.5,'in');w('h3','۶۰۰ میلیون',S[12]+3.3,.25,1)
k=S[16]-.2
def yrs(n,c): return ''.join(f'<div style="display:inline-block;width:{(720-16*(n-1))//n}px;height:78px;border-radius:14px;background:{c};margin-left:{16 if i<n-1 else 0}px"></div>' for i in range(n))
sc('i',h,k,T('i1',270,84)+f'<div class="card" id="i2" style="left:110px;top:430px;width:860px;height:390px"><div style="font-weight:900;font-size:60px;margin-top:30px">حسابدار: ۵ سال</div><div style="margin:20px 70px;white-space:nowrap;direction:rtl">{yrs(5,"#1c8f58")}</div><div style="font-weight:900;font-size:92px;color:#1c8f58" id="i3">سالی ۱۲۰</div></div><div class="card" id="i4" style="left:110px;top:860px;width:860px;height:390px"><div style="font-weight:900;font-size:60px;margin-top:30px">جدول مالیات: ۳ سال</div><div style="margin:20px 70px;white-space:nowrap;direction:rtl">{yrs(3,"#c8140f")}</div><div style="font-weight:900;font-size:92px;color:#c8140f" id="i5">سالی ۲۰۰</div></div>','lite','#eceeed')
w('i1','استهلاک سرورِ ۶۰۰ میلیونی',h);fx('i2',h+.25,'in');fx('i3',S[14],'pop');fx('i4',S[15],'in');fx('i5',S[15]+1.6,'pop')
l=S[19]-.2
sc('j',k,l,T('j1',270,84)+'<div class="n t" id="j2" style="top:400px;font-size:150px">۲۰۰ − ۱۲۰ = <span style="color:#c8140f">۸۰</span></div>'+T('j3',650,96,'','color:#6b6b6b')+'<div class="big" id="j4" style="left:0;right:0;text-align:center;top:780px;font-size:330px">۲۰</div><div class="pill" id="j5" style="left:110px;width:860px;top:1165px;height:140px;line-height:128px;font-size:62px;background:#c8140f;color:#fff;border-color:#8d0c08">بدهی مالیات انتقالی</div>','poster lite')
w('j1','امسال، مالیات کمتری دادی',k);fx('j2',k+.7,'slam');w('j3','× ۲۵٪ =',S[17]);fx('j4',S[17]+.95,'slam');fx('j5',S[18]+.2,'in')
m=S[21]-.15
sc('l',l,m,'<div class="big" id="l1x" style="left:0;right:0;text-align:center;top:420px;font-size:190px;color:#fff">پس دیدی؟</div><div class="big" id="l2x" style="left:0;right:0;text-align:center;top:760px;font-size:330px;color:#ef6a2b">داریم!</div>','','#080808')
fx('l1x',l,'slam');fx('l2x',S[20]-.05,'slam')
n=S[22]-.25
sc('m',m,n,grid+T('m0',270,90)+'<div class="card" id="m1" style="left:110px;top:440px;width:860px;height:300px"><div style="font-weight:900;font-size:74px;margin-top:50px">۱. مالیات امسال</div><div style="font-weight:600;font-size:50px;margin-top:14px;color:#555">همین حالا می‌دی</div></div><div class="card" id="m2" style="left:110px;top:800px;width:860px;height:400px"><div style="font-weight:900;font-size:74px;margin-top:40px">۲. مالیات انتقالی</div><div style="font-weight:600;font-size:50px;margin-top:10px;color:#555">بین سال‌ها جابه‌جا می‌شه</div><div style="position:relative;height:110px;margin:18px 90px;border-radius:20px;background:linear-gradient(90deg,#0000 32.6%,#0003 32.6% 33.3%,#0000 33.3% 66%,#0003 66% 66.7%,#0000 66.7%),#eee"><div id="mv" style="position:absolute;top:15px;width:180px;height:80px;border-radius:16px;background:#ef6a2b;color:#fff;font-weight:900;font-size:42px;line-height:76px">مالیات</div></div></div>','lite','#cfcfcd')
w('m0','دو تا مالیات، این‌ها',m);fx('m1',S[21]+.1,'in');fx('m2',S[21]+1.8,'in')
o=S[24]-.2
sc('n',n,o,'<div class="f" id="n1" style="bottom:auto;height:50%;background:#14774a"></div><div class="f" id="n2" style="top:50%;background:#a5110c"></div>'+T('n3',285,92,'','color:#fff')+'<div class="big" id="n4" style="left:0;right:0;text-align:center;top:470px;font-size:250px;color:#fff">دارایی</div>'+T('n5',1000,92,'','color:#fff')+'<div class="big" id="n6" style="left:0;right:0;text-align:center;top:1100px;font-size:190px;color:#fff">بدهی</div>')
w('n3','مالیات رو جلو دادی؟',n);fx('n4',S[22]+1.1,'slam');w('n5','عقب انداختی؟',S[23]-.05);fx('n6',S[23]+1.1,'slam')
sc('q',o,D,T('q0',265,80,'s')+'<div class="srv" id="q1" style="left:590px;top:430px;width:380px">'+'<div><b></b><b></b></div>'*4+'</div>'+'<div class="big" id="q2" style="left:70px;width:540px;text-align:center;top:440px;font-size:230px;color:#ffc48f">۹۰۰</div><div class="t" id="q3" style="left:70px;width:540px;right:auto;top:720px;font-size:70px"></div>'+T('q4',900,84)+'<div class="pill" id="q5" style="left:190px;top:1080px;background:#ef6a2b;border-color:#ffc49c;color:#fff;font-size:66px">جوابت رو کامنت کن</div>','gr')
w('q0','حالا نوبت تو',o,.2);fx('q1',S[25]-.1,'in');fx('q2',S[25]+.7,'slam');w('q3','میلیون',S[25]+1.1);w('q4','بدهی مالیات انتقالی چند؟',S[26],.2);fx('q5',S[27],'pop')
SUB=['یه فروش، دو تا مالیات؟|مگه می‌شه؟ مگه داریم؟','فرض کن یه شرکت نرم‌افزاری|قراردادی بسته به مبلغ ۱٬۲۰۰ میلیون','۹۰۰ تاش پول نرم‌افزاره|۳۰۰ تاش پول','پشتیبانی برای سه سال','تو حسابداری|امسال فقط ۱٬۰۰۰ تا درآمده','۲۰۰ تای بقیه|مال دو سال بعده','ولی مالیات می‌گه','فاکتور زدی؟|کل ۱٬۲۰۰ تا رو حساب کن','پس مالیات اون ۲۰۰ تا رو','زودتر دادی','۲۵ درصدش می‌شه ۵۰','این، دارایی مالیات انتقالیه','حالا برعکسش: همین شرکت|اول سال یه سرور خریده|۶۰۰ میلیون','حسابدار می‌گه|۵ سال کار می‌کنه','سالی ۱۲۰ تا هزینه','جدول مالیات می‌گه|۳ سال، سالی ۲۰۰ تا','پس امسال ۸۰ تا بیشتر|از سود مالیاتی کم شده','۲۵ درصدش می‌شه ۲۰','این، بدهی مالیات انتقالیه','پس دیدی؟','داریم!','یکی مالیاتیه که امسال می‌دی|یکی مالیاتی که|بین سال‌ها جابه‌جا می‌شه','جلوتر پرداخت کنی|می‌شه دارایی','عقب بندازی|می‌شه بدهی','حالا تو بگو','اگه سرور ۹۰۰ میلیون بود','بدهی مالیات انتقالی چند می‌شد؟','جوابت رو کامنت کن']
CH=[]
for (a,z),s in zip(J['seg'],SUB):
    ps=s.split('|'); tot=sum(len(p) for p in ps); t=a
    for p in ps: dd=(z-a)*len(p)/tot; CH.append([round(t,2),round(t+dd,2),p]); t+=dd
for i in range(len(CH)-1): CH[i].append(min(CH[i+1][0],CH[i][1]+.5))
CH[-1].append(CH[-1][1]+.8); json.dump({'fx':E,'sc':SC},open('fx.json','w'))
body+='''<div id="film"></div><div id="src" style="top:205px;font-size:26px"></div><div id="sub"></div><div class="f" id="gn" style="background:url(grain.png);mix-blend-mode:overlay;opacity:.4"></div><div class="f" id="fl" style="background:#fff"></div>'''
js='''const $=i=>document.getElementById(i),cl=x=>Math.max(0,Math.min(1,x)),eo=x=>1-Math.pow(1-cl(x),4),ei=x=>{x=cl(x);return x<.5?8*x**4:1-Math.pow(-2*x+2,4)/2},bk=x=>{x=cl(x)-1;return 1+2.4*x*x*x+1.4*x*x};
const W=[],SC=%s,WW=%s,FX=%s,CH=%s,SB=%s,D=%s;WW.forEach(([id,x,s,d,m])=>{const e=$(id);e.innerHTML=x.split(' ').map(w=>`<span class="w1">${w}</span>`).join(' ');[...e.children].forEach((n,i)=>W.push([n,s+i*d,m,i]))});
const fa=s=>String(s).replace(/\\d/g,d=>'۰۱۲۳۴۵۶۷۸۹'[d]);
window.R=(t,nosub)=>{for(const[i,a,b]of SC)$(i).style.visibility=t>=a&&t<b?'visible':'hidden';const cut=SC.find(s=>t>=s[1]&&t<s[2])||SC[SC.length-1],id=cut[0],u=t-cut[1];
 for(const[e,s,m,i]of W){const p=eo((t-s)/.5);e.style.opacity=p;e.style.transform=m?`scale(${1+(1-p)*1.1}) rotate(${(1-p)*-6}deg)`:`translateY(${(1-p)*60}px) rotate(${(1-p)*(i%%2?7:-7)}deg)`;e.style.filter=p<1?`blur(${(1-p)*(m?22:12)}px)`:'none'}
 for(const[i,s,k]of FX){const e=$(i);if(k=='slam'){const p=eo((t-s)/.35);e.style.opacity=p;e.style.transform=`scale(${1+(1-p)*.8},${(1+(1-p)*.8)*1.08})`;e.style.filter=p<1?`blur(${(1-p)*18}px)`:'none'}else{const p=(t-s)/.5,q=bk(p);e.style.opacity=cl(p*3);e.style.transform=k=='in'?`translateY(${(1-q)*220}px) scale(${.9+.1*q})`:`scale(${.4+.6*q})`}}
 const dk=['a','e','g','h','l','n','q'].includes(id);$('film').style.opacity=dk&&id!='n'?1:0;$('src').style.color=dk?'rgba(255,255,255,.75)':'rgba(20,20,20,.7)';$('src').textContent=['h','i','j'].includes(id)?'مثال فرضی · عمر مالیاتی سرور: جدول ماده ۱۴۹، ۳ سال':'مثال فرضی · استاندارد حسابداری ۳۵، مالیات بر درآمد · نرخ ۲۵٪';
 const n=Math.floor(t*12);$('gn').style.backgroundPosition=`${(n*137)%%540}px ${(n*211)%%960}px`;$('fl').style.opacity=u<.13&&cut[1]?.4*(1-u/.13):0;
 $('iv').style.transform=`rotate(${-3+t*.5}deg) scale(${1+t*.02})`;{const a=t<1.05?1:1,k1=Math.exp(-Math.max(0,t-SB[0])*7),k2=Math.exp(-Math.max(0,t-SB[0]-.35)*7);$('s1').style.transform=`rotate(-11deg) scale(${1+.35*k1*(t>=SB[0]?1:0)})`;$('s2').style.transform=`rotate(9deg) scale(${1+.35*k2*(t>=SB[0]+.35?1:0)})`;}
 $('bn').textContent=fa(Math.round(1200*ei((t-SB[1])/1.1)).toLocaleString('en-US')).replace(',','٬');
 {const p=ei((t-SB[2])/1.6);$('mv').style.left=(470-450*p)+'px'}
 if(id=='q')$('q1').style.transform+=` scale(${1+.03*Math.sin(t*3)})`;
 const c=CH.find(c=>t>=c[0]&&t<c[3]);$('sub').style.visibility=c&&!nosub&&id!='l'?'visible':'hidden';if(c){const w=c[2].split(' '),L=c[2].length;let x=0,k=0;const q=cl((t-c[0])/(c[1]-c[0]))*L;w.forEach((a,i)=>{if(q>=x)k=i;x+=a.length+1});const h='<span>'+w.map((a,i)=>`<i style="color:${i==k?'#ff9a5c':'#fff'}">${a}</i>`).join(' ')+'</span>';if($('sub')._h!=h){$('sub').innerHTML=h;$('sub')._h=h}}
};R(0)'''%(json.dumps(SC),json.dumps(W,ensure_ascii=False),json.dumps(E),json.dumps(CH,ensure_ascii=False),json.dumps([.62,S[1]+2.6,S[21]+2.6]),D)
open('p.html','w').write('<!DOCTYPE html><meta charset=utf-8><style>'+css+'</style><body>'+body+'<script>'+js+'</script></body>')
print(SC)
