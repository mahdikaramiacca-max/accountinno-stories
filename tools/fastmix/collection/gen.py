import json
F='/home/claude/w/node_modules/vazirmatn/fonts/ttf/Vazirmatn-'; EM='/home/claude/em/package/assets/'
css=''.join(f"@font-face{{font-family:V;font-weight:{w};src:url({F}{n}.ttf)}}" for w,n in [(500,'Medium'),(700,'Bold'),(900,'Black')])+'''
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;font-family:V;direction:rtl;background:#000}
.sc{position:absolute;inset:0;overflow:hidden}.dk{background:radial-gradient(ellipse at 50% 38%,#0e4a4a,#062423 60%,#021010);color:#f6eede}.lt{background:radial-gradient(ellipse at 50% 35%,#fbf6ea,#e9dfca);color:#17211f}
.e{position:absolute;left:80px;right:80px;text-align:center;font-weight:900;line-height:1.35}.r{color:#d9281c}.dk .r{color:#ff6a4d}.g{color:#0f8f5a}.dk .g{color:#4fe0a0}.o{color:#ffb43c}.m{font-weight:700}
.c{position:absolute;left:80px;width:920px;background:#fff;border-radius:40px;box-shadow:0 22px 50px rgba(0,0,0,.18);color:#17211f;padding:34px 230px 34px 40px;min-height:220px}.c img{position:absolute;right:36px;top:35px;width:150px}.c b{display:block;font-weight:900;font-size:66px;line-height:1.3}.c i{display:block;font-style:normal;font-weight:500;font-size:44px;line-height:1.45;color:#4a5553}
.im{position:absolute}.bx{position:absolute;left:130px;width:820px;height:130px;border-radius:65px;background:rgba(255,255,255,.12);border:4px solid rgba(255,255,255,.35);overflow:hidden}.bx div{position:absolute;right:0;top:0;bottom:0;border-radius:60px}
.pl{position:absolute;height:130px;line-height:122px;border-radius:65px;text-align:center;font-weight:900;font-size:58px;border:4px solid}
.mo{position:absolute;top:1235px;width:150px;height:150px;border-radius:34px;background:rgba(255,255,255,.1);text-align:center;font-weight:900;font-size:70px;line-height:150px}
#src{position:absolute;bottom:348px;left:80px;right:80px;text-align:center;font-weight:700;font-size:34px}#gn{position:absolute;inset:0;background:url(grain.png);mix-blend-mode:overlay;opacity:.3}'''
S=[];X=[];body=''
def sc(i,a,b,k,h): global body; S.append([i,a,b,k]); body+=f'<div id="{i}" class="sc {k}">{h}</div>'
def e(i,y,s,t,at,c='',k='in',st=''): X.append([i,at,k]); return f'<div class="e {c}" id="{i}" style="top:{y}px;font-size:{s}px;{st}">{t}</div>'
def c(i,y,ic,b,t,at,k='in'): X.append([i,at,k]); return f'<div class="c" id="{i}" style="top:{y}px"><img src="{EM}{ic}.webp"><b>{b}</b><i>{t}</i></div>'
def im(i,x,y,w,ic,at): X.append([i,at,'pop']); return f'<img class="im" id="{i}" src="{EM}{ic}.webp" style="left:{x}px;top:{y}px;width:{w}px">'
# 1
sc('a',0,5,'dk',im('a0',390,300,300,'1f4b8',-2)+e('a1',650,104,'روی کاغذ<br><span class="g">۱۰ میلیون سود</span> کردی',-2)+e('a2',1010,104,'ولی در واقع<br><span class="r">۲ میلیون عقبی!</span>',-2)+e('a3',1370,66,'چطور ممکنه؟',2,'o'))
sc('b',5,16,'lt',e('b1',270,84,'اول ببین معامله چی بود',5)+c('b2',430,'1f4e6','خرید جنس: ۸۰ میلیون','با پول خودت، بدون وام',5.8)+c('b3',690,'1f91d','فروش: ۹۰ میلیون','نسیه! مشتری گفت بعداً می‌ده',8)+c('b4',950,'1f4b0','سود: ۱۰ میلیون','۹۰ منهای ۸۰، تا اینجا عالیه',10.4)+e('b5',1240,62,'خیلی‌ها همین‌جا خوشحال می‌شن<br>و حساب رو می‌بندن',12.6,'m'))
# 2
sc('d',16,26,'lt',e('d1',270,84,'ولی پولت کجاست؟',-2)+c('d2',430,'23f3','۵ ماه دست مشتریه','یعنی دوره‌ی وصولت ۵ ماهه',16.6)+c('d3',750,'1f4c8','می‌تونست کار کنه','همون ۸۰ میلیون، با ماهی ۳٪ سود،<br>هر ماه ۲٫۴ میلیون درمیاورد',19)+e('d4',1105,76,'به این می‌گن<br><span class="r">هزینه‌ی مالیِ پنهان</span>',21.6)+e('d5',1345,54,'ارزش زمانی پول: پول امروز<br>از پول ۵ ماه بعد باارزش‌تره',23,'m'))
sc('f',26,39.5,'dk',e('f1',270,76,'هر ماه که پولت خوابیده<br>۲٫۴ میلیون از دستت می‌ره',26)+e('fn',560,230,'',-2,'','','line-height:1.2')+e('fu',840,64,'',-2,'m','')+'<div class="bx" style="top:1010px"><div id="fb"></div></div>'+''.join(f'<div class="mo" id="m{i}" style="right:{115+i*175}px">{x}</div>' for i,x in enumerate('۱۲۳۴۵'))+e('fl',1165,44,'ماه‌هایی که منتظر پولی',-2,'m','')+e('fe',1420,56,'۵ × ۲٫۴ = ۱۲ میلیون هزینه‌ی مالیِ پنهان',36.8,'o'))
sc('k',39.5,46,'lt',im('k0',430,290,220,'1f4d2',39.6)+e('k1',560,84,'دفتر حسابداری هنوز می‌گه<br><span class="g">۱۰ میلیون سود</span>',39.6)+e('k2',850,84,'چون این هزینه‌ی پنهان<br><span class="r">توی دفتر ثبت نمی‌شه</span>',41.4)+e('k3',1160,60,'ولی همون ۸۰ میلیون<br>توی این ۵ ماه می‌تونست<br>۱۲ میلیون سود بسازه',43.2,'m'))
# 3
sc('g',46,56,'lt',e('g1',270,80,'حالا کدوم مشتری بهتره؟',-2)+c('g2',420,'23f3','۹۰ میلیون، ۵ ماهه','گرون‌تر می‌خره، دیر پول می‌ده',46.8)+e('g3',690,76,'آخرش: ۲ میلیون عقبی',51,'r')+c('g4',860,'1f4b5','۸۶ میلیون، نقد','پولت همون روز آزاد می‌شه',48.6)+e('g5',1130,76,'آخرش: ۶ میلیون جلویی',52.6,'g')+e('g6',1290,58,'تخفیف دادی، ولی برنده‌ای',54,'m'))
sc('j',56,67,'lt',e('j1',270,80,'دوره‌ی وصولت رو حساب کن',56)+'<div class="c" id="j2" style="top:430px;padding:44px 30px;text-align:center"><b style="font-size:58px">مطالبات از مشتری‌ها</b><div style="height:6px;background:#17211f;margin:14px 110px"></div><b style="font-size:58px">فروش نسیه‌ی سال</b><b style="font-size:76px;color:#d9281c;margin-top:16px">× ۳۶۵ روز</b></div>'+e('j3',900,60,'مثلاً ۳۰۰ میلیون طلب داری<br>و سالی ۷۳۰ میلیون نسیه می‌فروشی',59.6,'m')+e('j4',1110,110,'<span class="r">۱۵۰ روز</span>',62)+e('j5',1290,60,'یعنی پولت ۵ ماه خوابیده',63,'m'))
sc('h',67,72,'dk',e('h1',400,72,'فقط نپرس «چند می‌خره؟»',67.1,'m')+e('h2',620,124,'بپرس<br><span class="o">«کِی پولش رو<br>می‌ده؟»</span>',68))
X+=[['j2',57,'in'],['i2',74.2,'pop'],['i3',74.5,'pop']]
sc('i',72,78,'dk',im('i0',415,300,250,'23f3',72.1)+e('i1',620,96,'مشتری‌های تو<br>چطوری پول می‌دن؟',72.1)+'<div class="pl" id="i2" style="left:560px;width:420px;top:1010px;background:#1fae74;border-color:#a5f3cf;color:#fff">بیشتر نقد 😎</div><div class="pl" id="i3" style="left:100px;width:420px;top:1010px;background:#d9281c;border-color:#ffb1a3;color:#fff">بیشتر نسیه 😅</div>'+e('i4',1210,54,'همین‌جا جواب بده',75,'m'))
ST=[0,16,46,78]
body+='<div id="src">مثال فرضی · سود ماهی ۳٪ ساده فرض شده · ACCOUNTINNO</div><div id="gn"></div>'
js='const S='+json.dumps(S)+',X='+json.dumps(X)+',ST='+json.dumps(ST)+''';const $=i=>document.getElementById(i),cl=x=>Math.max(0,Math.min(1,x)),eo=x=>1-Math.pow(1-cl(x),4),bk=x=>{x=cl(x);return 1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2)};
const fa=x=>x.toFixed(1).replace('.','٫').replace(/\\d/g,d=>'۰۱۲۳۴۵۶۷۸۹'[d]).replace('٫۰','');
window.R=t=>{t+=1e-6;let cu=S[S.length-1];for(const s of S){const v=t>=s[1]&&t<s[2];$(s[0]).style.visibility=v?'visible':'hidden';if(v)cu=s}
for(const[i,s,k]of X){const e=$(i);if(!k)continue;const p=(t-s)/.55,q=bk(p);e.style.opacity=cl(p*3);e.style.transform=k=='in'?`translateY(${(1-eo(p))*110}px)`:`translateY(${Math.sin(t*2.2)*10}px) scale(${.5+.5*q})`}
let v=10,n=0;for(let k=0;k<5;k++){const a=27.3+k*1.9;v-=2.4*eo((t-a)/.9);if(t>=a)n=k+1;$('m'+k).style.background=t>=a?(k==4?'#ff6a4d':'#ffb43c'):'rgba(255,255,255,.1)';$('m'+k).style.color=t>=a?'#17211f':'#f6eede'}
const neg=v<-.05;$('fn').textContent=fa(Math.abs(v));$('fn').style.color=neg?'#ff6a4d':v<3?'#ffb43c':'#4fe0a0';$('fu').textContent=neg?'میلیون عقبی':'میلیون جلویی';$('fb').style.width=Math.max(0,v*10)+'%';$('fb').style.background=v<3?'#ffb43c':'#4fe0a0';
$('src').style.color=cu[3]=='dk'?'rgba(246,238,222,.75)':'rgba(23,33,31,.7)';const f=Math.floor(t*12);$('gn').style.backgroundPosition=`${f*137%540}px ${f*211%960}px`};R(0)'''
json.dump({'sc':[s[:3] for s in S],'st':ST,'fx':[[i,s,k] for i,s,k in X if s>0 and k]+[[f'm{k}',27.3+k*1.9,'tick'] for k in range(5)]},open('fx.json','w'))
open('p.html','w').write('<!DOCTYPE html><meta charset=utf-8><style>'+css+'</style><body>'+body+'<script>'+js+'</script></body>')
