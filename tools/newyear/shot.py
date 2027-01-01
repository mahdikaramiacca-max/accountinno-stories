import gen
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920})
    for n,t in (('newyear_2027',1),('newyear_2027_background',0)):
        open(n+'.html','w').write('<!DOCTYPE html><meta charset=utf-8><style>'+gen.css+'html{overflow:hidden}</style><body><div style="position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden">'+gen.build(t)+'</div></body>');g.goto(f'file:///home/claude/stories/ny/{n}.html');g.wait_for_timeout(500);g.screenshot(path=n+'.png')
    b.close()
