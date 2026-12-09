"""Continuous music across a story series: one normalized segment, fade-in only on story 1, fade-out only on the last,
split into exact 8 s pieces so story k continues where story k-1 stopped. Logs usage to USAGE.md."""
import subprocess, sys, datetime, pathlib
def mux(track, start, videos, outs, label, dur=8.0, lufs=-19):
    n=len(videos); total=n*dur; seg='/tmp/_mseg.wav'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(start),'-t',str(total),'-i',track,'-af',
        f'loudnorm=I={lufs}:TP=-2,afade=t=in:d=0.5,afade=t=out:st={total-1.0}:d=1.0','-ar','48000','-ac','2',seg],check=True)
    for k,(v,o) in enumerate(zip(videos,outs)):
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',v,'-ss',str(k*dur),'-t',str(dur),'-i',seg,'-map','0:v','-map','1:a',
            '-c:v','copy','-c:a','aac','-b:a','160k','-t',str(dur),'-movflags','+faststart',o],check=True)
    log=pathlib.Path('/home/claude/stories/music/USAGE.md')
    with log.open('a') as f: f.write(f'- {datetime.date.today()} | {pathlib.Path(track).name} | {start}s–{start+total:.0f}s | {label}\n')
if __name__=='__main__':
    track,start,label=sys.argv[1],float(sys.argv[2]),sys.argv[3]; vids=sys.argv[4::2]; outs=sys.argv[5::2]
    mux(track,start,vids,outs,label)
