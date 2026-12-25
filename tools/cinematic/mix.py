import subprocess,glob
S='/home/claude/accountinno-stories/tools/sfx/'
ev=[('whoosh',4.8,.35),('stamp',5.45,.3),('paper',8.35,.45),('paper',8.7,.45),('stamp',13.2,.35),('whoosh',15.6,.25),('stamp',20.35,.35),('stamp',24.8,.35),('whoosh',29.45,.3),('stamp',36.45,.5),('pop',41.6,.35),('pop',42.3,.35)]
c=['ffmpeg','-loglevel','error','-y','-i','v.mp4','-ss','36','-t','47','-i',glob.glob('/mnt/user-data/uploads/403ffb81*.mp3')[0],'-i','vo.mp3']
for e in ev: c+=['-i',S+e[0]+'.wav']
n=len(ev)
f='[2:a]highpass=f=70,aresample=44100,aformat=channel_layouts=stereo,loudnorm=I=-15:TP=-2,aresample=44100,apad=whole_dur=47,asplit[v][k];[1:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.55,afade=t=in:d=0.6,afade=t=out:st=44.5:d=2.5[m0];[m0][k]sidechaincompress=threshold=0.03:ratio=5:attack=60:release=600[m];'
f+=''.join(f'[{i+3}:a]aresample=44100,adelay={int(e[1]*1000)}:all=1,volume={e[2]}[s{i}];' for i,e in enumerate(ev))
f+='[m][v]'+''.join(f'[s{i}]' for i in range(n))+f'amix=inputs={n+2}:normalize=0:duration=first,alimiter=limit=0.84:level=0,atrim=0:47[a]'
c+=['-filter_complex',f,'-map','0:v','-map','[a]','-c:v','libx264','-preset','medium','-b:v','9M','-maxrate','12M','-bufsize','18M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','worldcom_voice.mp4']
subprocess.run(c,check=True)
