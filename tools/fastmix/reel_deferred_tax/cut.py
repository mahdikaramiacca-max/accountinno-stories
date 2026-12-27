import subprocess,json
V=[(5.26,8.64),(9.48,13.50),(14.36,16.93),(17.30,18.87),(19.76,22.50),(23.0,25.07),(25.56,26.68),(27.12,29.95),(31.18,32.69),(33.12,33.85),(34.61,36.20),(36.62,38.44),(38.92,43.31),(44.18,45.96),(46.41,47.74),(48.33,51.07),(51.78,54.42),(55.06,56.54),(57.04,58.72),(59.34,59.96),(60.31,60.68),(61.34,65.48),(66.66,68.69),(69.15,71.28),(71.83,72.47),(73.09,74.73),(75.15,76.97),(77.60,78.77)]
G={0:.32,1:.42,3:.45,5:.40,7:.5,11:.55,12:.45,15:.45,18:.55,20:.5,21:.5,23:.5}
P=[];O=[];t=0.12
for i,(a,b) in enumerate(V):
    g=min(G.get(i,.28),(V[i+1][0]-b) if i+1<len(V) else 1)
    pa=max(a-(.12 if i else .12),(V[i-1][1]+a)/2 if i else 0); O.append((t,t+b-a))
    end=min(b+.18,(V[i+1][0]+b)/2 if i+1<len(V) else b+.4); P.append((pa,end,t-(a-pa))); t+=b-a+g
D=t+1.3; json.dump({'seg':O,'dur':D},open('seg.json','w'))
f='[0:a]aresample=48000,highpass=f=75,afftdn=nr=14:nf=-42:tn=1,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3500:t=q:w=1.2:g=2.5,acompressor=threshold=-24dB:ratio=3:attack=8:release=140:makeup=5dB,deesser=i=0.3[c];[c]asplit=%d'%len(P)+''.join(f'[c{i}]' for i in range(len(P)))+';'
f+=''.join(f'[c{i}]atrim={a:.3f}:{e:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={e-a-.05:.3f}:d=0.05,adelay={max(0,int(o*1000))}:all=1[p{i}];' for i,(a,e,o) in enumerate(P))
f+=''.join(f'[p{i}]' for i in range(len(P)))+f'amix=inputs={len(P)}:normalize=0:duration=longest,loudnorm=I=-15:TP=-1.5:LRA=7,aresample=48000,apad=whole_dur={D:.3f}[a]'
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','raw.m4a','-filter_complex',f,'-map','[a]','-ac','1','vo.wav'],check=True); print(D,[round(x[0],2) for x in O])
