import json,subprocess,glob
F=json.load(open('fx.json')); D=json.load(open('seg.json'))['dur']; S='/home/claude/accountinno-stories/tools/sfx/'; M=glob.glob('/mnt/user-data/uploads/883d8081*.mp3')[0]
ev=[('stamp',.62,.35),('stamp',.97,.35)]+[('whoosh',s[1]-.08,.22) for s in F['sc'][1:]]+[(({'slam':'stamp'}).get(k,'pop')),s,({'slam':.28}).get(k,.3)] if 0 else [('stamp',.62,.35),('stamp',.97,.35)]+[('whoosh',s[1]-.08,.22) for s in F['sc'][1:]]+[('stamp' if k=='slam' else 'pop',s,.28 if k=='slam' else .3) for _,s,k in F['fx']]
c=['ffmpeg','-loglevel','error','-y','-i','v.mp4','-ss','14','-t',str(D),'-i',M,'-i','vo.wav']
for e in ev: c+=['-i',S+e[0]+'.wav']
f=f'[2:a]aresample=44100,aformat=channel_layouts=stereo,asplit[v][k];[1:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.32,afade=t=in:d=0.3,afade=t=out:st={D-1.8}:d=1.8[m0];[m0][k]sidechaincompress=threshold=0.03:ratio=4:attack=40:release=500[m];'
f+=''.join(f'[{i+3}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={int(e[1]*1000)}:all=1,volume={e[2]}[s{i}];' for i,e in enumerate(ev))
f+='[m][v]'+''.join(f'[s{i}]' for i in range(len(ev)))+f'amix=inputs={len(ev)+2}:normalize=0:duration=first,alimiter=limit=0.84:level=0[a]'
subprocess.run(c+['-filter_complex',f,'-map','0:v','-map','[a]','-shortest','-c:v','libx264','-preset','medium','-b:v','7M','-maxrate','10M','-bufsize','14M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','reel_deferred_tax.mp4'],check=True)
