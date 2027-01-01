from playwright.sync_api import sync_playwright
F='/home/claude/w/node_modules/vazirmatn/fonts/ttf/Vazirmatn-'
css=''.join(f"@font-face{{font-family:V;font-weight:{w};src:url({F}{n}.ttf)}}" for w,n in [(500,'Medium'),(700,'Bold'),(900,'Black')])+'''
*{margin:0;box-sizing:border-box}html,body{overflow:hidden}body{width:1080px;height:1920px;position:relative;font-family:V;direction:rtl;color:#fff6e6;text-align:center;background:#000}
.bg{position:absolute;inset:0;background:url(/mnt/user-data/uploads/87543d0f-image.jpg) center/cover}.dk{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,4,2,.35),rgba(8,4,2,.66) 16%,rgba(8,4,2,.66) 78%,rgba(8,4,2,.4))}
.c{position:absolute;left:80px;right:80px;top:265px;height:1300px;display:flex;flex-direction:column;justify-content:space-between;align-items:center;text-shadow:0 3px 18px rgba(0,0,0,.85)}
h1{font-weight:900;font-size:86px;line-height:1.3;color:#ffcf73}.p{font-weight:700;font-size:52px;line-height:1.75}.q{font-weight:500;font-size:47px;line-height:1.75}.q b{font-weight:700;color:#ffd993}.e{font-weight:900;font-size:60px;color:#ffcf73}hr{width:160px;border:0;border-top:3px solid rgba(255,207,115,.7)}.l{direction:ltr;font-weight:900;font-size:34px;letter-spacing:5px;opacity:.9}'''
H='<h1>سال نو میلادی رو<br>تبریک می‌گم</h1><div class="p">امیدوارم در سال جدید<br>شادی مردممون بیشتر بشه<br>غصه‌ها کمتر بشه<br>خونواده‌ها پرپول‌تر و بچه‌ها شاداب‌تر<br>کنار خانواده‌ها باشن…</div><hr>'
A='<div class="q">روزگار سختیه و باید<br><b>آتش زد در خرمن خوشبختی<br>تا همه خوشبخت باشن…</b></div>'
B='<div class="q">روزگار سختیه و به قول خیام:<br><b>گر بر فلکم دست بُدی چون یزدان<br>برداشتمی من این فلک را ز میان<br>از نو فلکی دگر چنان ساختمی<br>کآزاده به کام دل رسیدی آسان</b></div>'
Z='<div class="e">به امید روزهای رنگین‌کمانی</div><div class="l">ACCOUNTINNO</div>'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920})
    for n,q in (('newyear_photo_2',B),):
        x=css if q==A else css.replace('font-size:52px;line-height:1.75','font-size:47px;line-height:1.6').replace('font-size:47px;line-height:1.75','font-size:45px;line-height:1.65').replace('font-size:86px','font-size:80px')
        open(n+'.html','w').write('<!DOCTYPE html><meta charset=utf-8><style>'+x+'</style><body><div class="bg"></div><div class="dk"></div><div style="position:absolute;left:70px;top:245px;direction:ltr;font-weight:900;font-size:96px;line-height:1.1;letter-spacing:2px;background:linear-gradient(180deg,#fff0bd,#ffb93c);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 3px 10px #000)">2027</div><div class="c" style="top:345px;height:1225px">'+H+q+Z+'</div></body>')
        g.goto(f'file:///home/claude/stories/ny2/{n}.html');g.wait_for_timeout(700);print(g.evaluate("[...document.querySelectorAll('.c>*')].map(e=>Math.round(e.getBoundingClientRect().bottom))"));g.screenshot(path=n+'.jpg',type='jpeg',quality=94)
    b.close()
