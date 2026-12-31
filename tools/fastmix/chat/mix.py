import json,subprocess,glob
F=json.load(open('fx.json')); S='/home/claude/accountinno-stories/tools/sfx/'; U='/mnt/user-data/uploads/'
M=glob.glob(U+'0b1d9490*.mp3')[0]; D=glob.glob(U+'42e8670d*.mp3')[0]; P=F['st']; t0,t1=F['th']
EV=[(n,t,v) for n,v in (('pop',.45),('stamp',.6),('whoosh',.35)) for t in F[n]]
for k in (1,2):
    a,z=P[k-1],P[k]; ev=[e for e in EV if a<=e[1]<z]
    c=['ffmpeg','-loglevel','error','-y','-ss',str(a),'-t',str(z-a),'-i','v.mp4','-ss',str(38+a),'-t',str(z-a),'-i',M,'-ss','45','-t',str(z-a),'-i',D]
    for e in ev: c+=['-i',S+e[0]+'.wav']
    q=f"between(t,{t0-a},{t1-a})"
    f=f"[1:a]aresample=44100,aformat=channel_layouts=stereo,volume='if({q},0,0.55)':eval=frame,afade=t=out:st={z-a-(1.5 if k==2 else .05)}:d={1.5 if k==2 else .05}[m];[2:a]aresample=44100,aformat=channel_layouts=stereo,volume='if({q},1.1,0)':eval=frame[d];"
    f+=''.join(f'[{i+3}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={int((e[1]-a)*1000)}:all=1,volume={e[2]}[s{i}];' for i,e in enumerate(ev))+'[m][d]'+''.join(f'[s{i}]' for i in range(len(ev)))+f'amix=inputs={len(ev)+2}:normalize=0:duration=first,loudnorm=I=-16:TP=-1.5,aresample=44100[a]'
    subprocess.run(c+['-filter_complex',f,'-map','0:v','-map','[a]','-c:v','libx264','-preset','medium','-b:v','6M','-maxrate','9M','-bufsize','12M','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-movflags','+faststart',f'chat_{k}.mp4'],check=True)
