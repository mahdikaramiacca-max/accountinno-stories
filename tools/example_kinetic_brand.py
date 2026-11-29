from kin import story, BAR
import pathlib
ME=lambda n: pathlib.Path(f"/home/claude/accountinno-stories/photos/illustrations/{n}.png").resolve().as_uri()
def big(t,size=230,anim="slam",extra=""): return f'<div class="w" style="font-size:{size}px;animation:{anim} .5s @D both;{extra}">{t}</div>'
def top(inner): return f'<div style="position:absolute;top:360px;left:0;right:0;padding:0 70px">{inner}</div>'
def pic(n,h=640,side="right",d=".25s"): return f'<img src="{ME(n)}" style="position:absolute;bottom:0;{side}:40px;height:{h}px;animation:rise .5s calc(@D + {d}) both">'
def pic_edge(n,h=680): return f'<img src="{ME(n)}" style="position:absolute;bottom:0;right:0;height:{h}px;animation:rise .5s calc(@D + .25s) both">'
def says(t="🎙️ مهدی می‌گه:",bg="#111",fg="#FFD23F"): return f'<div style="display:inline-block;font-size:54px;font-weight:900;padding:14px 34px;border-radius:60px;background:{bg};color:{fg};margin-bottom:40px;animation:slam .45s @D both">{t}</div>'
def badge(t,c): return f'<div style="display:inline-block;font-size:30px;font-weight:800;margin-top:44px;padding:10px 22px;border:2px solid {c};border-radius:12px;color:{c};animation:rise .5s calc(@D + .6s) both">{t}</div>'
def line(t,d,size=78): return f'<div class="w" style="font-size:{size}px;margin:16px 0;animation:rise .45s calc(@D + {d}s) both">{t}</div>'
S1=[("#E63946","#fff",says()+"<br>"+big("۱۰ سال",230,"rise","animation-delay:calc(@D + .3s)")),
    ("#111","#fff",big('برند <span class="hl" style="--hl:#E63946">ساختی</span>',150,"rise")),
    ("#FFD23F","#111",big("میلیاردها<br>خرج تبلیغات 💸",130,"rise")),
    ("#F4F1EA","#111",top(big("ارزشش توی<br>ترازنامه؟ 🤔",130))+pic("q_man_shrug_red",640,"right")),
    ("#1D3557","#fff",big("حدس بزن 🎯",190)),
    ("#E63946","#fff",top(big("جواب در<br>استوری بعد 👉",130,"rise"))+pic("q_man_magnifier_wink",620,"left"))]
S2=[("#1C6DD0","#fff",big('برندی که<br><span class="hl" style="--hl:#0d2140">خودت</span> ساختی',140)),
    ("#F4F1EA","#0d2140",big("توی ترازنامه<br>چقدره؟",150,"rise")),
    ("#0d2140","#fff",line("الف) ارزش بازارش",.05)+line("ب) جمع هزینه‌ی تبلیغات",.35)+line("ج) هیچی!",.65)),
    ("#111","#FFD23F",big("جواب… 🥁",190,"rise")),
    ("#FFD23F","#111",f'<div style="animation:shake .35s calc(@D + .45s) 2 both">{big("ج) صفر! 😱",190)}</div>'+badge("✅ مصوب · IAS 38 بند ۶۳","#0d2140")),
    ("#1C6DD0","#fff",big("برند، سرعنوان و<br>فهرست مشتریانِ<br>«ساخت داخل»<br>دارایی نیستن",88,"rise"))]
S3=[("#1D3557","#fff",big("حالا…",220,"rise")),
    ("#F4F1EA","#1D3557",big('یه شرکت <span class="hl" style="--hl:#A8DADC">دیگه</span>',150)),
    ("#457B9D","#fff",big("همون برند رو<br>می‌خره 🛒",140,"rise")),
    ("#111","#fff",big("ثبت میشه:",170)),
    ("#FFD23F","#111",f'<div style="animation:shake .35s calc(@D + .5s) 1 both">{big("۴۰<br>میلیارد 💰",200)}</div>'),
    ("#1D3557","#fff",big("برند خریداری‌شده<br>به ارزش منصفانه",100,"rise")+badge("✅ مصوب · IFRS 3 · مثال فرضی","#A8DADC"))]
S4=[("#111","#FFD23F",big("📌 یادت بمونه",140)),
    ("#E63946","#fff",big("بسازی ← صفر",150,"rise")),
    ("#FFD23F","#111",big("بخری ← ثبت",150,"rise")),
    ("#6b4bd1","#fff",big("ولی شاید<br>عوض بشه!",150)+badge("⏳ بازنگری IAS 38 · IASB نوامبر ۲۰۲۶","#fff")),
    ("#F4F1EA","#111",says()+"<br>"+big("IASB دو کار<br>رو شروع کرده:",96,"rise","animation-delay:calc(@D + .3s)")+line("📝 بهبود افشای نامشهودها",.8,58)+line("🔍 بازنگری هدفمند «شناخت»",1.1,58)+badge("📚 منبع: IASB · تصمیمات نوامبر ۲۰۲۶","#6b4bd1")),
    ("#111","#fff",top(says("🎙️ مهدی می‌پرسه:","#FFD23F","#111")+"<br>"+big("برند ساخت خودت<br>باید توی ترازنامه بیاد؟",84,"rise","animation-delay:calc(@D + .3s)"))+'<div style="position:absolute;top:980px;left:0;right:0">'+line("✅ آره   ❌ نه",.7,90)+line("ریپلای کن 💬",1.0,64)+"</div>"+pic("q_four_purple",480,"left","1.1s"))]
for n,sc in (("f1",S1),("f2",S2),("f3",S3),("f4",S4)):
    t=story(sc,f"{n}.html"); open(f"{n}.sec","w").write(f"{t:.2f}")
