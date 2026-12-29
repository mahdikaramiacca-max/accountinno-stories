import sys,subprocess,os,math
from playwright.sync_api import sync_playwright
mode=sys.argv[1]; B=60/92
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']); g=b.new_page(viewport={'width':1080,'height':1920})
    g.on('pageerror',lambda e:print('ERR',e)); g.goto('file:///home/claude/stories/nine/p.html'); g.wait_for_timeout(500)
    if mode=='k':
        import cv2,numpy as np
        ts=[float(x) for x in sys.argv[2].split(',')]; n=int(sys.argv[3]); ims=[]
        for t in ts: g.evaluate(f'R({t})'); ims.append(cv2.resize(cv2.imdecode(np.frombuffer(g.screenshot(type='jpeg',quality=90),np.uint8),1),(324,576),interpolation=cv2.INTER_AREA))
        while len(ims)%n: ims.append(ims[0]*0)
        cv2.imwrite('sheet.jpg',np.vstack([np.hstack(ims[i:i+n]) for i in range(0,len(ims),n)]))
    else:
        a,z,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        f=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-r','30','tmp_'+o],stdin=subprocess.PIPE)
        for i in range(a,z): g.evaluate(f'R({i/30})'); f.stdin.write(g.screenshot(type='jpeg',quality=92))
        f.stdin.close(); assert f.wait()==0; os.rename('tmp_'+o,o)
    b.close()
