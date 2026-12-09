"""Continuous music for a story series + sound effects at animation times. events: {story_index: [(t,'paper'|'pop'|'whoosh'|'stamp'),...]}"""
import subprocess, numpy as np, soundfile as sf, datetime, pathlib
SR=48000; SFX='/home/claude/stories/sfx/'
def _load(f):
    x,s=sf.read(f); x=x.mean(1) if x.ndim>1 else x
    if s!=SR:
        import librosa; x=librosa.resample(x,orig_sr=s,target_sr=SR)
    return x
def build(track,start,videos,outs,events,label,dur=8.0,lufs=-19,fxgain=0.5):
    n=len(videos); total=n*dur
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(start),'-t',str(total),'-i',track,'-af',
        f'loudnorm=I={lufs}:TP=-2,afade=t=in:d=0.5,afade=t=out:st={total-1.0}:d=1.0','-ar',str(SR),'-ac','1','/tmp/_mseg.wav'],check=True)
    m,_=sf.read('/tmp/_mseg.wav'); L=len(m); mix=m*0.85
    fx={k:_load(SFX+k+'.wav') for k in ['paper','pop','whoosh','stamp']}
    for k,evs in events.items():
        for t,name in evs:
            i=int((k*dur+t)*SR); x=fx[name][:max(0,L-i)]; mix[i:i+len(x)]+=x*fxgain
    sf.write('/tmp/_mix.wav',np.clip(mix,-1,1),SR)
    for k,(v,o) in enumerate(zip(videos,outs)):
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',v,'-ss',str(k*dur),'-t',str(dur),'-i','/tmp/_mix.wav','-map','0:v','-map','1:a',
            '-c:v','copy','-c:a','aac','-b:a','160k','-ac','2','-t',str(dur),'-movflags','+faststart',o],check=True)
    with open('/home/claude/stories/music/USAGE.md','a') as f: f.write(f'- {datetime.date.today()} | {pathlib.Path(track).name} | {start}s–{start+total:.0f}s | {label} (+sfx)\n')
