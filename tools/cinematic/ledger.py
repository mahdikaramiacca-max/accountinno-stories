from playwright.sync_api import sync_playwright
F='/home/claude/w/node_modules/vazirmatn/fonts/ttf/Vazirmatn-'
rows=[('هزینه‌ی اجاره‌ی خطوط، سال ۲۰۰۱','۳٬۰۵۵'),('هزینه‌ی اجاره‌ی خطوط، فصل اول ۲۰۰۲','۷۹۷')]
def page(big=True):
    r=''.join(f'<tr><td class=a>{a}</td><td class=n>{n}</td></tr>' for a,n in rows)
    e=''.join('<tr><td class=a>&nbsp;</td><td class=n></td></tr>' for _ in range(5))
    return f'''<meta charset=utf-8><style>@font-face{{font-family:V;font-weight:800;src:url(file://{F}ExtraBold.ttf)}}@font-face{{font-family:V;font-weight:500;src:url(file://{F}Medium.ttf)}}
body{{margin:0;width:900px;height:1200px;font-family:V;direction:rtl;color:#2c2118;background:radial-gradient(ellipse at 50% 45%,#ead9b4,#dcc594 70%,#b99a62);}}
.p{{padding:70px 60px}}h1{{font-size:74px;font-weight:800;margin:0;text-align:center;border-bottom:7px double #2c2118;padding-bottom:20px}}h2{{font-size:32px;font-weight:500;text-align:center;margin:16px 0 26px}}
table{{width:100%;border-collapse:collapse;font-size:36px;font-weight:500}}td{{border-bottom:2px solid #8d6f47;height:86px}}.n{{border-right:4px double #a3392c;text-align:center;width:200px;font-weight:800;font-size:46px}}
.s{{font-size:46px;font-weight:800;text-align:center;margin-top:34px}}</style><div class=p><h1>دارایی‌ها</h1><h2>میلیون دلار</h2><table>{r}{e}</table></div>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(viewport={'width':900,'height':1200},device_scale_factor=1.5)
    open('/tmp/l.html','w').write(page()); g.goto('file:///tmp/l.html'); g.wait_for_timeout(300); g.screenshot(path='ledger.png'); b.close()
