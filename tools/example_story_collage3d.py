import pathlib
D=pathlib.Path('/home/claude/stories/var2')
F='file:///home/claude/stories/fonts/package/fonts/ttf/Vazirmatn-'
A='file:///home/claude/stories/assets3d/'
fa=lambda n: str(n).translate(str.maketrans("0123456789","۰۱۲۳۴۵۶۷۸۹"))
N=3
CSS=f"""<style>
@font-face{{font-family:V;src:url({F}Black.ttf);font-weight:900}}
@font-face{{font-family:V;src:url({F}ExtraBold.ttf);font-weight:800}}
@font-face{{font-family:V;src:url({F}Bold.ttf);font-weight:700}}
@font-face{{font-family:V;src:url({F}Medium.ttf);font-weight:500}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;font-family:V,sans-serif;direction:ltr}}
body{{background-color:#F4EFE4;background-image:linear-gradient(#cfdbe3 2px,transparent 2px),linear-gradient(90deg,#cfdbe3 2px,transparent 2px);background-size:60px 60px}}
.vig{{position:absolute;inset:0;background:radial-gradient(circle at 50% 45%,transparent 55%,rgba(60,40,10,.18))}}
.w{{position:absolute;inset:0;direction:rtl}}
.ltr{{direction:ltr;unicode-bidi:isolate;display:inline-block}}
.paper{{position:absolute;background:#fff;box-shadow:0 22px 40px rgba(0,0,0,.22);padding:30px 36px;color:#141414;box-sizing:border-box}}
.tape{{position:absolute;width:160px;height:50px;background:rgba(255,226,120,.82)}}
.strip{{display:inline-block;font-weight:900;padding:6px 26px 14px;box-shadow:0 14px 26px rgba(0,0,0,.28);color:#141414;background:#fff}}
.k{{background:#141414;color:#fff}} .y{{background:#FFD21F}}
.stamp{{display:inline-block;border:8px solid #E5383B;color:#E5383B;border-radius:14px;padding:4px 24px;font-weight:900;background:rgba(255,255,255,.88)}}
.c{{position:absolute;left:0;right:0;text-align:center}}
.e3{{position:absolute;filter:drop-shadow(0 16px 18px rgba(0,0,0,.25))}}
.prog{{position:absolute;top:60px;left:40px;right:40px;display:flex;gap:10px}} .prog i{{flex:1;height:8px;border-radius:4px}}
.foot{{position:absolute;bottom:90px;left:80px;right:80px;display:flex;justify-content:space-between;font-size:26px;color:#777;font-weight:700}}
@keyframes drop{{0%{{opacity:0;transform:translateY(-140px) rotate(var(--r,0deg)) scale(1.15)}}60%{{opacity:1}}100%{{opacity:1;transform:rotate(var(--r,0deg))}}}}
@keyframes slideIn{{0%{{opacity:0;transform:translateX(320px) rotate(var(--r,0deg))}}100%{{opacity:1;transform:rotate(var(--r,0deg))}}}}
@keyframes slideInL{{0%{{opacity:0;transform:translateX(-320px) rotate(var(--r,0deg))}}100%{{opacity:1;transform:rotate(var(--r,0deg))}}}}
@keyframes stampIn{{0%{{opacity:0;transform:scale(2.2) rotate(-14deg)}}70%{{opacity:1;transform:scale(.94) rotate(-7deg)}}100%{{opacity:1;transform:scale(1) rotate(-7deg)}}}}
@keyframes pop{{0%{{opacity:0;transform:scale(.3) rotate(var(--r,0deg))}}70%{{opacity:1;transform:scale(1.12) rotate(var(--r,0deg))}}100%{{opacity:1;transform:scale(1) rotate(var(--r,0deg))}}}}
@keyframes bob{{0%,100%{{transform:translateY(0) rotate(var(--r,0deg))}}50%{{transform:translateY(-16px) rotate(var(--r,0deg))}}}}
</style>"""
def an(n,d,dur=.45): return f'animation:{n} {dur}s {int(d*1000)}ms cubic-bezier(.2,.9,.25,1.05) both'
def e3(name,x,y,size,d=0,r=0,side='left'): return f'<img class="e3" src="{A}{name}.png" style="{side}:{x}px;top:{y}px;width:{size}px;--r:{r}deg;{an("pop",d,.4)}">'
def bob(name,x,y,size,d=0,r=0,side='left'): return f'<div style="position:absolute;{side}:{x}px;top:{y}px;{an("pop",d,.4)}"><img class="e3" src="{A}{name}.png" style="position:relative;width:{size}px;--r:{r}deg;animation:bob 2.4s {int(d*1000)+400}ms ease-in-out infinite"></div>'
def prog(k): return '<div class="prog">'+''.join(f'<i style="background:{"#141414" if i<=k else "rgba(0,0,0,.15)"}"></i>' for i in range(1,N+1))+'</div>'
def page(k,body,tag): return f"<!DOCTYPE html><html><head><meta charset='utf-8'>{CSS}</head><body><div class='vig'></div><div class='w'>{prog(k)}{body}<div class='foot'><span>مهدی کرمی · <span class='ltr'>@accountinno</span></span><span class='ltr'>{tag}</span></div></div></body></html>"
S={}
S[1]=page(1,f'''
<div style="position:absolute;top:130px;right:60px"><span class="strip" style="font-size:28px;--r:2deg;{an('pop',0,.3)}">💡 مثال فرضی</span></div>
<div class="c" style="top:250px"><span class="strip k" style="font-size:74px;--r:-2deg;{an('pop',0,.3)}">بودجه‌ی مواد ترکید!</span></div>
<div class="paper" style="top:450px;right:100px;width:400px;text-align:center;--r:3deg;{an('drop',0,.4)}"><div class="tape" style="top:-24px;left:110px;transform:rotate(-5deg)"></div><div style="font-size:36px;font-weight:800">📋 بودجه</div><div style="font-size:150px;font-weight:900;line-height:1.1">{fa(100)}</div><div style="font-size:30px">میلیون تومن</div></div>
<div class="paper" style="top:530px;left:100px;width:400px;text-align:center;--r:-4deg;{an('drop',.15,.4)}"><div class="tape" style="top:-24px;left:120px;transform:rotate(6deg)"></div><div style="font-size:36px;font-weight:800">🧾 واقعی</div><div style="font-size:150px;font-weight:900;line-height:1.1;color:#E5383B">{fa(130)}</div><div style="font-size:30px">میلیون تومن</div></div>
{e3('collision',40,430,190,.3,-10)}
<div class="c" style="top:960px"><span class="stamp ltr" style="font-size:84px;animation:stampIn .4s 500ms both">+{fa(30)}%</span></div>
<div class="c" style="top:1160px"><span class="strip y" style="font-size:78px;--r:1.5deg;{an('slideIn',1.0)}">مقصر کیه؟</span></div>
{bob('detective_3d_default',90,1110,190,1.3,8)}
<div class="c" style="top:1320px"><span class="strip" style="font-size:44px;--r:-1deg;{an('slideInL',1.7)}">🅰️ قیمت گرون شد &nbsp;یا&nbsp; 🅱️ بیشتر مصرف کردیم</span></div>
<div class="c" style="top:1470px"><span class="strip" style="font-size:30px;font-weight:800;color:#6b4bd1;--r:1deg;{an('pop',3.0,.35)}">✅ جواب کوییز دیروز: {fa(3)} میلیون (ماهی {fa(1)} × {fa(3)} ماه)</span></div>
''','CMA · Variance')
s5=4.6
def bar(label,val,base,col,d,txt):
    return f'<div style="flex:1;position:relative;height:640px"><div style="position:absolute;left:14px;right:14px;bottom:{base*s5}px;height:{val*s5}px;background:{col};transform-origin:bottom;animation:grow .45s {int(d*1000)}ms cubic-bezier(.2,.9,.25,1.05) both;box-shadow:0 8px 14px rgba(0,0,0,.15)"></div><div style="position:absolute;left:0;right:0;bottom:{(base+val)*s5+12}px;text-align:center;font-size:42px;font-weight:900;{an("pop",d+.35,.3)}">{txt}</div><div style="position:absolute;left:0;right:0;bottom:-60px;text-align:center;font-size:30px;font-weight:800">{label}</div></div>'
S[2]=page(2,f'''
<style>@keyframes grow{{from{{transform:scaleY(0)}}to{{transform:scaleY(1)}}}}</style>
<div style="position:absolute;top:130px;right:60px"><span class="strip" style="font-size:28px;--r:2deg;{an('pop',0,.3)}">📘 آموزشی · مثال فرضی</span></div>
<div class="c" style="top:230px"><span class="strip k" style="font-size:56px;--r:-1.5deg;{an('pop',0,.3)}">۳۰ میلیون از کجا اومد؟</span></div>
<div class="paper" style="top:390px;left:70px;right:70px;height:900px;--r:1deg;{an('drop',.15,.4)}"><div class="tape" style="top:-24px;right:90px;transform:rotate(4deg)"></div><div class="tape" style="top:-24px;left:90px;transform:rotate(-5deg)"></div>
 <div style="position:absolute;left:40px;right:40px;top:60px;display:flex;direction:rtl">
  {bar('بودجه',100,0,'#9aa3ad',.5,fa(100))}
  {bar('💰 قیمت',26,100,'#E5383B',1.2,'<span class="ltr">+'+fa(26)+'</span>')}
  {bar('📦 مقدار',4,126,'#E08A00',2.0,'<span class="ltr">+'+fa(4)+'</span>')}
  {bar('واقعی',130,0,'#141414',2.7,fa(130))}
 </div>
 <div style="position:absolute;left:40px;right:40px;top:700px;height:3px;background:#141414"></div>
 <div style="position:absolute;left:0;right:0;bottom:24px;text-align:center;font-size:26px;color:#666;font-weight:700">ارقام به میلیون تومن</div>
</div>
{e3('money_with_wings',740,380,170,1.5,-12)}
<div class="c" style="top:1370px"><span class="stamp" style="font-size:62px;animation:stampIn .4s 3300ms both">مقصر اصلی: قیمت!</span></div>
<div class="c" style="top:1530px"><span class="strip y" style="font-size:40px;--r:1deg;{an('slideIn',4.2)}">واحد خرید 😅 &nbsp;|&nbsp; واحد تولید 😇</span></div>
''','CMA · Variance')
S[3]=page(3,f'''
<div class="c" style="top:150px"><span class="strip k" style="font-size:54px;--r:-2deg;{an('pop',0,.3)}">اسکرین‌شات بگیر</span></div>
{e3('pushpin',150,135,120,.2,-15)}
<div class="paper" style="top:310px;left:80px;right:80px;--r:1deg;{an('drop',.1,.4)}"><div class="tape" style="top:-24px;left:90px;transform:rotate(-6deg)"></div><div class="tape" style="top:-24px;right:90px;transform:rotate(5deg)"></div>
 <div style="font-size:44px;font-weight:900;text-align:center;margin-bottom:14px">تحلیل انحراف مواد</div>
 <div style="font-size:33px;font-weight:700;line-height:2">💰 <b>قیمت</b> = (قیمت واقعی − قیمت بودجه) × مقدار واقعی<br>📦 <b>مقدار</b> = (مقدار واقعی − مقدار بودجه) × قیمت بودجه</div>
 <div style="text-align:center;margin-top:16px"><span style="background:#FFD21F;font-size:32px;font-weight:900;padding:6px 20px">قیمت + مقدار = کل انحراف</span></div></div>

<div class="c" style="top:1340px"><span class="strip y" style="font-size:46px;--r:-1deg;{an('slideIn',1.2)}">کوییز: جواب بده</span></div>
{bob('backhand_index_pointing_up_3d_default',170,1300,140,1.5,-6)}
''','CMA · Variance')
for k,h in S.items(): (D/f'k{k}.html').write_text(h)
print('ok')
