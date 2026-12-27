import subprocess,glob
S='/home/claude/accountinno-stories/tools/sfx/'; M=glob.glob('/mnt/user-data/uploads/42e8670d*.mp3')[0]
def go(v,o,d,st,ev,end):
    c=['ffmpeg','-loglevel','error','-y','-i',v,'-ss',str(st),'-t',str(d),'-i',M]
    for e in ev: c+=['-i',S+e[0]+'.wav']
    f=f'[1:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.8,afade=t=in:d=0.4'+(f',afade=t=out:st={d-2}:d=2' if end else '')+'[m];'
    f+=''.join(f'[{i+2}:a]aresample=44100,adelay={int(e[1]*1000)}:all=1,volume={e[2]}[s{i}];' for i,e in enumerate(ev))
    f+='[m]'+''.join(f'[s{i}]' for i in range(len(ev)))+f'amix=inputs={len(ev)+1}:normalize=0:duration=first,loudnorm=I=-15:TP=-1.5,aresample=44100[a]'
    subprocess.run(c+['-filter_complex',f,'-map','0:v','-map','[a]','-c:v','libx264','-preset','medium','-b:v','8M','-maxrate','11M','-bufsize','16M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',o],check=True)
go('v1.mp4','tesco_1.mp4',15.5,75,[('stamp',.05,.5),('whoosh',4.55,.5),('paper',5.0,.7),('stamp',7.75,.4),('whoosh',9.95,.4),('pop',11.4,.4),('pop',11.8,.4),('pop',12.2,.4)],False)
go('v2.mp4','tesco_2.mp4',16.5,90.5,[('stamp',.05,.5),('whoosh',4.65,.5),('stamp',5.45,.6),('whoosh',8.85,.4),('stamp',9.35,.7),('pop',12.3,.4)],True)
