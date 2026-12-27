from playwright.sync_api import sync_playwright
F='/home/claude/w/node_modules/vazirmatn/fonts/ttf/Vazirmatn-'
m='۱۲۳۴۵۶۷۸۹'
cells=''.join(f'<div class=c><b>{n}</b><span>ماه</span></div>' for n in list(m)+['۱۰'])
h=f'''<meta charset=utf-8><style>@font-face{{font-family:V;font-weight:800;src:url(file://{F}ExtraBold.ttf)}}@font-face{{font-family:V;font-weight:500;src:url(file://{F}Medium.ttf)}}
body{{margin:0;width:900px;height:1200px;font-family:V;direction:rtl;color:#2c2118;background:radial-gradient(ellipse at 50% 45%,#ead9b4,#dcc594 70%,#b99a62)}}
.p{{padding:70px 60px;text-align:center}}h1{{font-size:70px;font-weight:800;margin:0;border-bottom:7px double #2c2118;padding-bottom:20px}}.a{{font-size:150px;font-weight:800;line-height:1.2;margin-top:24px}}.u{{font-size:50px;font-weight:800}}.h{{font-size:42px;font-weight:500;margin:26px 0 30px}}
.g{{display:grid;grid-template-columns:repeat(5,1fr);gap:14px}}.c{{border:4px solid #8d6f47;height:170px;display:flex;flex-direction:column;align-items:center;justify-content:center}}.c b{{font-size:66px;line-height:1.1}}.c span{{font-size:28px}}</style>
<div class=p><h1>قرارداد تخفیف</h1><div class=a>۱۰۰</div><div class=u>میلیون تومان</div><div class=h>بابت فروشِ ۱۰ ماه</div><div class=g>{cells}</div></div>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(viewport={'width':900,'height':1200},device_scale_factor=1.5)
    open('/tmp/d.html','w').write(h); g.goto('file:///tmp/d.html'); g.wait_for_timeout(300); g.screenshot(path='ledger.png'); b.close()
