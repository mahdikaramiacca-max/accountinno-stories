import subprocess,glob
S='/home/claude/accountinno-stories/tools/sfx/'; M=glob.glob('/mnt/user-data/uploads/0b1d9490*.mp3')[0]; B=60/92
def go(v,o,d,st,ev,end,b0):
    c=['ffmpeg','-loglevel','error','-y','-i',v,'-ss',f'{st:.3f}','-t',f'{d:.3f}','-i',M]
    for e in ev: c+=['-i',S+e[0]+'.wav']
    f='[1:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.75'+(f',afade=t=out:st={d-1.6}:d=1.6' if end else ',afade=t=in:d=0.05')+'[m];'
    f+=''.join(f'[{i+2}:a]aresample=44100,adelay={max(0,int((e[1]-b0)*B*1000))}:all=1,volume={e[2]}[s{i}];' for i,e in enumerate(ev))
    f+='[m]'+''.join(f'[s{i}]' for i in range(len(ev)))+f'amix=inputs={len(ev)+1}:normalize=0:duration=first,loudnorm=I=-15:TP=-1.5,aresample=44100[a]'
    subprocess.run(c+['-filter_complex',f,'-map','0:v','-map','[a]','-c:v','libx264','-preset','medium','-b:v','7M','-maxrate','10M','-bufsize','14M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',o],check=True)
go('v1.mp4','tesco_new_1.mp4',509/30,.12,[('whoosh',2.8,.4),('stamp',3.5,.5),('stamp',6,.6),('stamp',6.75,.45),('stamp',7.5,.45),('stamp',8.25,.55),('whoosh',9.8,.4)]+[('pop',10.3+k*1.15,.6) for k in range(6)]+[('whoosh',18.3,.4),('pop',20,.35),('pop',20.5,.35),('pop',21,.35)],False,0)
go('v2.mp4','tesco_new_2.mp4',528/30,.12+509/30,[('stamp',26,.5),('whoosh',29.8,.4),('stamp',32,.4),('paper',35.1,.7),('stamp',36,.5),('stamp',39,.6),('stamp',39.75,.45),('stamp',40.5,.45),('stamp',41.25,.55),('pop',43.1,.6),('pop',44.5,.6),('whoosh',46.8,.4),('stamp',48,.5)],True,26)
