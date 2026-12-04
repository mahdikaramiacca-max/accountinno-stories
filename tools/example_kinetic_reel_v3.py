exec(open('/home/claude/stories/reel20c/head.py').read())
def kin(t,seq):
    for k,(tx,bg,fg,sz,d) in enumerate(seq):
        word(t,t+d,tx,bg,fg,sz,left=(k%2==1)); t+=d
    return t
lab=lambda s,txt,dark=True: f'<div style="position:absolute;top:220px;left:0;right:0;text-align:center"><span style="border:2px solid {"#ffffff66" if dark else NV+"66"};color:{"#ffffffcc" if dark else NV};border-radius:30px;padding:6px 24px;font-size:30px;font-weight:700;animation:up .3s {ms(s)} both;display:inline-block">{txt}</span></div>'
darkbg=f'<div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 40%,#1b2350,{DK} 70%)"></div>'
# 1 intro 0-4.5
kin(0,[('یه',NV,'#fff',170,.45),('استاندارد','#fff',NV,150,.55),('جدید',NV,'#fff',170,.5),('<span class="ltr">IFRS 20</span>','#fff',NV,190,1.3),('اسمشو',NV,'#fff',160,.6),('شنیدی؟ 🤔',NV,YL,160,1.1)])
# 2 who 4.5-10
s=4.5
add(s,10,f'''{darkbg}
<div class="c" style="top:300px;height:160px"><div style="font-size:56px;font-weight:800;color:#fff;animation:whoosh .25s {ms(s)} ease-out both">مال کیه؟</div></div>
<div class="c" style="top:520px;height:300px;flex-direction:row;gap:60px"><div style="font-size:200px;animation:zin .3s {ms(s+.4)} both,zap .5s {ms(s+1)} 4">⚡</div><div style="font-size:200px;animation:zin .3s {ms(s+.7)} both">💧</div><div style="font-size:200px;animation:zin .3s {ms(s+1.0)} both">🔥</div></div>
<div class="c" style="top:880px;height:160px"><div style="font-size:100px;font-weight:900;color:{YL};animation:whoosh .25s {ms(s+1.4)} ease-out both">برق · آب · گاز</div></div>
<div class="c" style="top:1120px;height:300px"><div style="font-size:52px;font-weight:800;color:#fff;line-height:1.6;animation:up .35s {ms(s+2.2)} both">ناظر تعیین می‌کنه<br><span style="color:{YL}">چقدر</span> و <span style="color:{YL}">کِی</span> از مشتری پول بگیرن</div></div>''')
# 3 problem 10-15.5
s=10
add(s,15.5,f'''<div style="position:absolute;inset:0;background:{DK}"></div>{lab(s,'❗ مشکل: اختلاف زمانی')}
<div class="c" style="top:420px;height:240px"><div style="font-size:84px;font-weight:900;color:#fff;animation:whoosh .22s {ms(s+.2)} ease-out both">خدمت: <span style="color:{YL}">امروز</span> ⚡</div></div>
<div class="c" style="top:660px;height:240px"><div style="font-size:84px;font-weight:900;color:#fff;animation:whooshL .22s {ms(s+1.0)} ease-out both">پولش: <span style="color:{YL}">سال‌ها بعد</span> 🧾</div></div>
<div style="position:absolute;left:140px;right:140px;top:960px;height:10px;background:{YL};border-radius:6px;transform-origin:right;animation:bar .6s {ms(s+1.6)} both;transform:scaleX(0)"></div>
<div class="c" style="top:1080px;height:260px"><div style="font-size:56px;font-weight:800;color:#fff;line-height:1.6;animation:up .35s {ms(s+2.4)} both">پس درآمد امسال<br><span style="background:#D7263D;padding:0 16px;border-radius:10px">عملکرد واقعی</span> رو نشون نمیده 😬</div></div>''')
# 4 definitions 15.5-22
s=15.5
card=lambda top,bg,t1,t2,d: f'<div style="position:absolute;left:70px;right:70px;top:{top}px;background:{bg};border-radius:34px;padding:40px 40px;text-align:center;color:#fff;animation:whoosh .3s {ms(d)} ease-out both"><div style="font-size:66px;font-weight:900">{t1}</div><div style="font-size:40px;font-weight:700;margin-top:16px;line-height:1.6">{t2}</div></div>'
add(s,22,f'''<div style="position:absolute;inset:0;background:#fff"></div>
<div class="c" style="top:220px;height:140px"><div style="font-size:60px;font-weight:900;color:{NV};animation:whoosh .25s {ms(s)} ease-out both">دو مفهوم جدید 👇</div></div>
{card(440,'#0a7d4f','⬆️ دارایی تنظیمی','حقِ <b>اضافه کردن</b> مبلغ<br>به تعرفه‌های آینده',s+.6)}
{card(900,'#C0263A','⬇️ بدهی تنظیمی','تعهدِ <b>کم کردن</b> مبلغ<br>از تعرفه‌های آینده',s+2.6)}''')
# 5 worked example 22-34 : bar chart without vs with
s=22
def bars(vals,color,x0,delay):
    out=''
    for i,v in enumerate(vals):
        h=abs(v)*2.5; top=(760-h) if v>0 else 760
        out+=f'<div style="position:absolute;left:{x0+(2-i)*150}px;top:{top}px;width:100px;height:{max(h,6)}px;background:{color};border-radius:10px;transform-origin:{"bottom" if v>0 else "top"};animation:bar .4s {ms(delay+i*.25)} both"></div><div style="position:absolute;left:{x0+(2-i)*150-10}px;width:120px;text-align:center;top:{(top-58) if v>0 else (760+h+6)}px;font-size:40px;font-weight:900;color:{color};animation:up .3s {ms(delay+i*.25+.3)} both"><span class="ltr">{"+" if v>0 else ("−" if v<0 else "")}{str(abs(v)).translate(str.maketrans("0123456789","۰۱۲۳۴۵۶۷۸۹")) if v else "۰"}</span></div>'
    return out
def chart(top,title,vals,color,delay,note):
    yrs=''.join(f'<div style="position:absolute;left:{280+(2-i)*150-10}px;width:120px;text-align:center;top:1090px;font-size:34px;font-weight:800;color:#fff">سال {["۱","۲","۳"][i]}</div>' for i in range(3))
    return f'<div style="position:absolute;inset:0;transform:translateY({top}px)">' \
           f'<div style="position:absolute;left:0;right:0;top:400px;text-align:center;font-size:56px;font-weight:900;color:#fff;animation:whoosh .25s {ms(delay-.4)} ease-out both">{title}</div>' \
           f'<div style="position:absolute;left:220px;right:220px;top:760px;height:4px;background:#ffffff55"></div>{bars(vals,color,280,delay)}{yrs}' \
           f'<div style="position:absolute;left:0;right:0;top:1200px;text-align:center;font-size:44px;font-weight:800;color:{color};animation:up .3s {ms(delay+1.1)} both">{note}</div></div>'
add(s,25.8,f'''<div style="position:absolute;inset:0;background:{DK}"></div>{lab(s,'💡 مثال فرضی و ساده‌شده')}
<div class="c" style="top:420px;height:600px"><div style="font-size:60px;font-weight:800;color:#fff;line-height:1.7;animation:up .35s {ms(s+.2)} both">سال ۱: <span style="color:{YL}">۱۰۰ واحد</span> هزینه‌ی اضافه 🔥<br>جبران: سال ۲ و ۳<br><span style="color:{YL}">هر سال ۵۰ تا</span> از قبض‌ها 🧾</div></div>''')
add(25.8,30,f'''<div style="position:absolute;inset:0;background:{DK}"></div>{lab(25.8,'💡 مثال فرضی و ساده‌شده')}{chart(-80,'❌ بدون IFRS 20',[-100,50,50],'#ff5a6e',26.3,'سود بالا و پایین میره 🎢')}''')
add(30,34,f'''<div style="position:absolute;inset:0;background:{DK}"></div>{lab(30,'💡 مثال فرضی و ساده‌شده')}{chart(-80,'✅ با IFRS 20',[0,0,0],'#5be3a0',30.5,'سال ۱: ۱۰۰ دارایی تنظیمی ثبت میشه ✅<br>اثر روی سود: صاف و واقعی')}''')
# 6 statements 34-41 phone
s=34
row=lambda lab,val,st='': f'<div style="display:flex;justify-content:space-between;padding:12px 6px;border-bottom:2px solid #eef;font-size:28px;font-weight:700;{st}"><span>{lab}</span><span class="ltr">{val}</span></div>'
hl=lambda inner,c,d: f'<div style="background:linear-gradient({c},{c}) no-repeat right/0% 100%;animation:hl .5s {ms(d)} both">{inner}</div>'
screen=f'''<div style="background:{NV};color:#fff;padding:22px 16px 14px;font-size:28px;font-weight:900;text-align:center">صورت سود و زیان</div>
<div style="padding:6px 20px;color:#1a1a2e">{row('درآمد عملیاتی','•••')}{hl(row('درآمد (هزینه) تنظیمی','NEW','color:#0a5;font-weight:900'),YL,s+1.4)}{row('بهای تمام‌شده','•••')}</div>
<div style="background:{NV};color:#fff;padding:18px 16px 12px;font-size:28px;font-weight:900;text-align:center;margin-top:12px">صورت وضعیت مالی</div>
<div style="padding:6px 20px;color:#1a1a2e">{row('دارایی‌های جاری','•••')}{hl(row('دارایی تنظیمی (جاری/غیرجاری)','NEW','color:#0a5;font-weight:900'),YL,s+3.0)}{row('بدهی‌های جاری','•••')}{hl(row('بدهی تنظیمی (جاری/غیرجاری)','NEW','color:#c22;font-weight:900'),'#ffb3b3',s+3.8)}</div>'''
add(s,41,f'''<div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 50%,#ffffff,#dfe2ee)"></div>
<div style="position:absolute;top:150px;left:0;right:0;text-align:center"><span style="font-size:60px;font-weight:900;color:{NV};animation:whoosh .22s {ms(s)} ease-out both;display:inline-block">کجای صورت‌ها میاد؟ 📊</span></div>
<div style="position:absolute;left:230px;top:330px;width:620px;height:1040px;border-radius:70px;background:#111;padding:22px;box-sizing:border-box;box-shadow:40px 60px 80px #0004;animation:phone .7s {ms(s+.2)} cubic-bezier(.2,1,.3,1) both">
 <div style="width:100%;height:100%;border-radius:50px;background:#fff;overflow:hidden">{screen}</div></div>
<div class="c" style="top:1440px;height:200px"><div style="font-size:42px;font-weight:800;color:{NV};line-height:1.6;animation:up .3s {ms(s+1.8)} both">خالص درآمد و هزینه‌ی تنظیمی<br><span style="background:{YL};padding:0 12px">جزو درآمد</span> طبقه‌بندی میشه</div></div>''')
# 7 notes 41-46
s=41
add(s,46,f'''<div style="position:absolute;inset:0;background:{NV}"></div>
<div class="c" style="top:360px;height:160px"><div style="font-size:70px;font-weight:900;color:#fff;animation:whoosh .25s {ms(s)} ease-out both">یادداشت‌ها 📋</div></div>
<div style="position:absolute;left:120px;right:120px;top:600px;background:#fff;border-radius:28px;padding:30px 40px;color:{NV};animation:zin .35s {ms(s+.5)} both">
 <div style="font-size:40px;font-weight:900;text-align:center;margin-bottom:6px">گردش دارایی تنظیمی</div><div style="font-size:26px;font-weight:700;text-align:center;margin-bottom:14px;opacity:.7">💡 ادامه‌ی همون مثال فرضی</div>
 {''.join(f'<div style="display:flex;justify-content:space-between;font-size:36px;font-weight:700;padding:10px 0;border-bottom:2px dashed #dde;animation:up .3s {ms(s+.9+i*.35)} both"><span>{a}</span><span>{b}</span></div>' for i,(a,b) in enumerate([('مانده‌ی اول سال ۲','۱۰۰'),('− بازیافت از قبض‌ها','(۵۰)'),('مانده‌ی پایان سال ۲','۵۰')]))}
</div>
<div class="c" style="top:1280px;height:120px"><div style="font-size:44px;font-weight:800;color:{YL};animation:up .3s {ms(s+2.6)} both">صورت تطبیق دارایی‌ها و بدهی‌های تنظیمی</div></div>''')
# 8 date 46-51
kin(46,[('اجرا',NV,'#fff',170,.7),('از','#fff',NV,170,.5),('۱ ژانویه',NV,YL,170,1.0),('۲۰۲۹','#fff',NV,230,1.2),('جای <span class="ltr">IFRS 14</span>',NV,'#fff',120,1.6)])
# 9 CTA + logo 51-56
s=51
add(s,53.8,f'''<div style="position:absolute;inset:0;background:{DK}"></div>
<div class="c" style="top:640px;height:300px"><div style="font-size:80px;font-weight:900;color:#fff;line-height:1.4;animation:whoosh .22s {ms(s)} ease-out both">شرکت‌های برق و آب ما</div><div style="font-size:110px;font-weight:900;color:{YL};animation:whooshL .22s {ms(s+.6)} ease-out both">آماده‌ان؟ 😅</div></div>
<div class="c" style="top:1080px;height:120px"><div style="font-size:56px;font-weight:800;color:#fff;animation:zin .3s {ms(s+1.3)} both">کامنت کن 👇</div></div>''')
s=53.8
add(s,T,f'''<div style="position:absolute;inset:0;background:{NV}"></div>
<div class="c" style="top:820px;height:140px"><div style="border:5px solid #fff;padding:12px 40px;font-size:76px;font-weight:900;color:#fff;letter-spacing:2px;animation:zin .35s {ms(s)} both" class="ltr">ACCOUNTINNO</div></div>
<div class="c" style="top:990px;height:80px"><div style="font-size:40px;font-weight:700;color:#cfd3ff;animation:up .3s {ms(s+.4)} both">حسابداری، به زبون آدمیزاد ✨ فالو کن</div></div>''')
src=f'<div style="position:absolute;bottom:70px;left:0;right:0;text-align:center;font-size:24px;font-weight:700;color:#8a90c8;z-index:9">منبع: <span class="ltr">IFRS Foundation · ifrs.org</span></div>'
(D/'reel.html').write_text(f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{css}{''.join(kf)}</style></head><body>{''.join(layers)}{src}</body></html>")
print('ok',len(layers))
