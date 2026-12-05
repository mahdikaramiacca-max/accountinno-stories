import sys, pathlib
from playwright.sync_api import sync_playwright
sys.path.insert(0,'/home/claude/stories'); from vrender import STEP_JS
D=pathlib.Path('/home/claude/stories/issa'); FPS=25; T=61.0
def run(times=None, outdir='frames'):
    od=D/outdir; od.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg=b.new_page(viewport={"width":1080,"height":1920})
        pg.goto((D/'reel.html').as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
        if times is None:
            a=int(sys.argv[2]) if len(sys.argv)>2 else 0; z=int(sys.argv[3]) if len(sys.argv)>3 else int(T*FPS)
            for i in range(a,z):
                pg.evaluate(STEP_JS,i*1000/FPS); pg.screenshot(path=str(od/f'{i:04d}.png'),omit_background=True)
        else:
            for t in times:
                pg.evaluate(STEP_JS,t*1000); pg.screenshot(path=str(od/f'k{int(t*1000):05d}.png'),omit_background=True)
        b.close()
if __name__=='__main__':
    if sys.argv[1]=='keys': run([float(x) for x in sys.argv[2].split(',')],'keys')
    else: run()
