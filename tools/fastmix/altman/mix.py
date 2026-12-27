import subprocess,glob
S='/home/claude/accountinno-stories/tools/sfx/'; M=glob.glob('/mnt/user-data/uploads/0b1d9490*.mp3')[0]; B=60/92
def go(v,o,d,st,ev,end,b0):
    c=['ffmpeg','-loglevel','error','-y','-i',v,'-ss',f'{st:.3f}','-t',f'{d:.3f}','-i',M]
    for e in ev: c+=['-i',S+e[0]+'.wav']
    f='[1:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.75'+(f',afade=t=out:st={d-1.6}:d=1.6' if end else ',afade=t=in:d=0.05')+'[m];'
    f+=''.join(f'[{i+2}:a]aresample=44100,adelay={max(0,int((e[1]-b0)*B*1000))}:all=1,volume={e[2]}[s{i}];' for i,e in enumerate(ev))
    f+='[m]'+''.join(f'[s{i}]' for i in range(len(ev)))+f'amix=inputs={len(ev)+1}:normalize=0:duration=first,loudnorm=I=-15:TP=-1.5,aresample=44100[a]'
    subprocess.run(c+['-filter_complex',f,'-map','0:v','-map','[a]','-c:v','libx264','-preset','medium','-b:v','7M','-maxrate','10M','-bufsize','14M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',o],check=True)
go('v1.mp4','altman_1.mp4',567/30,.12,[('stamp',4,.6),('stamp',4.75,.45),('stamp',5.5,.45),('stamp',6.25,.55),('whoosh',7.8,.4)]+[('pop',9+k*2,.6) for k in range(5)]+[('stamp',19,.5),('whoosh',21.3,.4),('pop',22.8,.35),('pop',23.3,.35),('pop',23.8,.35)],False,0)
go('v2.mp4','altman_2.mp4',509/30,.12+567/30,[('stamp',29,.7),('whoosh',32.8,.4),('stamp',35.6,.4),('stamp',39,.6),('stamp',40.25,.45),('stamp',41,.5),('pop',44.3,.6),('pop',46,.6),('whoosh',48.8,.4),('stamp',50,.5)],True,29)
