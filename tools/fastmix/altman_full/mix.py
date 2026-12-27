import subprocess,glob,math
S='/home/claude/accountinno-stories/tools/sfx/'; M=glob.glob('/mnt/user-data/uploads/0b1d9490*.mp3')[0]; B=60/92; P=[0,31,62,89,126,169]
EV=[('stamp',6.8,.45),('stamp',10.6,.6),('whoosh',13.9,.35)]+[('pop',18.4+k*.16,.3) for k in range(0,7,2)]+[('stamp',25.6,.5),('stamp',31,.5),('whoosh',37.8,.4),('pop',39,.6),('pop',40.2,.6),('stamp',46.8,.55),('pop',53.8,.5),('pop',54.5,.5),('pop',55.2,.5),('whoosh',70.8,.35),('whoosh',79.8,.35),('whoosh',97.8,.35)]+[('stamp',x+2.8,.4) for x in (62,71,80,89,98)]+[('pop',109.2+k*1.1,.5) for k in range(5)]+[('whoosh',117.8,.4),('pop',119.6,.35),('pop',120.1,.35),('pop',120.6,.35),('stamp',126,.7),('whoosh',130.8,.4),('pop',141,.55),('pop',143,.55),('pop',145,.55),('pop',152,.55),('pop',154.4,.55),('whoosh',158.8,.4),('stamp',165,.5)]
for k in range(1,6):
    a,z=[math.ceil(P[j]*B*30-1e-6)/30 for j in(k-1,k)]; d=z-a; ev=[e for e in EV if P[k-1]<=e[1]<P[k]]
    c=['ffmpeg','-loglevel','error','-y','-i',f'v{k}.mp4','-ss',f'{.12+a:.3f}','-t',f'{d:.3f}','-i',M]
    for e in ev: c+=['-i',S+e[0]+'.wav']
    f='[1:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.7'+(f',afade=t=out:st={d-2}:d=2' if k==5 else '')+f',apad=whole_dur={d:.3f}[m];'+''.join(f'[{i+2}:a]aresample=44100,adelay={max(0,int((e[1]*B-a)*1000))}:all=1,volume={e[2]}[s{i}];' for i,e in enumerate(ev))+'[m]'+''.join(f'[s{i}]' for i in range(len(ev)))+f'amix=inputs={len(ev)+1}:normalize=0:duration=first,loudnorm=I=-16:TP=-1.5,aresample=44100[a]'
    subprocess.run(c+['-filter_complex',f,'-map','0:v','-map','[a]','-c:v','libx264','-preset','medium','-b:v','6M','-maxrate','9M','-bufsize','12M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',f'altman_full_{k}.mp4'],check=True)
