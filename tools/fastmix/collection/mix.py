import json,subprocess,glob
F=json.load(open('fx.json')); S='/home/claude/accountinno-stories/tools/sfx/'; M=glob.glob('/mnt/user-data/uploads/e9bc8ce9*.mp3')[0]; P=F['st']; OFF=150
EV=[('whoosh',s[1],.3) for s in F['sc'] if s[1] not in P]+[('stamp' if k=='tick' else 'pop',s,.4) for i,s,k in F['fx'] if k in('tick','pop') or i[0] in 'bdgjk']
for k in (1,2,3):
    a,z=P[k-1],P[k]; d=z-a; ev=[e for e in EV if a<=e[1]<z]
    c=['ffmpeg','-loglevel','error','-y','-ss',str(a),'-t',str(d),'-i','v.mp4','-ss',str(OFF+a),'-t',str(d),'-i',M]
    for e in ev: c+=['-i',S+e[0]+'.wav']
    f='[1:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.8'+(f',afade=t=out:st={d-2}:d=2' if k==3 else '')+'[m];'+''.join(f'[{i+2}:a]aresample=44100,adelay={int((e[1]-a)*1000)}:all=1,volume={e[2]}[s{i}];' for i,e in enumerate(ev))+'[m]'+''.join(f'[s{i}]' for i in range(len(ev)))+f'amix=inputs={len(ev)+1}:normalize=0:duration=first,loudnorm=I=-16:TP=-1.5,aresample=44100[a]'
    subprocess.run(c+['-filter_complex',f,'-map','0:v','-map','[a]','-c:v','libx264','-preset','medium','-b:v','6M','-maxrate','9M','-bufsize','12M','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-movflags','+faststart',f'collect_{k}.mp4'],check=True)
