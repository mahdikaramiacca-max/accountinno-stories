import sys,subprocess
from playwright.sync_api import sync_playwright
mode=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']); g=b.new_page(viewport={'width':1080,'height':1920})
    g.on('pageerror',lambda e:print('ERR',e)); g.goto('file:///home/claude/stories/alt/p.html'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(500)
    if mode=='k':
        import cv2,numpy as np
        ts=[x*60/92 for x in (0,3.8,7.8,14,21.3,24,28.8,29.05,32.8,38.8,43.3,48.8,54.8,34.9)]; ims=[]
        for t in ts:
            g.evaluate(f'R({t})'); ims.append(cv2.resize(cv2.imdecode(np.frombuffer(g.screenshot(type='jpeg',quality=90),np.uint8),1),(324,576),interpolation=cv2.INTER_AREA))
        cv2.imwrite('sheet.jpg',np.vstack([np.hstack(ims[i:i+7]) for i in (0,7)]))
    else:
        a,z,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        f=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r','30','tmp_'+out],stdin=subprocess.PIPE)
        for i in range(a,z): g.evaluate(f'R({i/30})'); f.stdin.write(g.screenshot(type='jpeg',quality=92))
        f.stdin.close(); assert f.wait()==0; import os; os.rename('tmp_'+out,out)
    b.close()
