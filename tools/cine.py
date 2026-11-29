"""Original cinematic piano (emotional, uplifting): rolling 16th-note piano arpeggios, string swell,
octave bass, soft cinematic boom. bpm default 74.67 -> 2 beats = 1.607s (matches kinetic cut length)."""
import numpy as np, wave, sys
sys.path.insert(0,'/home/claude/stories')
from somber import piano, lp, mtof
from emo import strings
SR=44100
PROGS=[[[9,12,16],[5,9,12],[0,4,7],[7,11,14]],     # vi IV I V
       [[0,4,7],[7,11,14],[9,12,16],[5,9,12]],     # I V vi IV
       [[5,9,12],[0,4,7],[7,11,14],[9,12,16]]]     # IV I V vi
def make(seed,dur,path,bpm=74.67):
    r=np.random.default_rng(seed); beat=60/bpm; bar=4*beat; root=int(r.integers(52,58)); pr=PROGS[seed%3]
    n=int(dur*SR); L=np.zeros(n); R=np.zeros(n)
    def add(b,s,x,g=1.0):
        if 0<=s<n: e=min(n,s+len(x)); b[s:e]+=g*x[:e-s]
    nb=int(dur/bar)+1
    for i in range(nb):
        ch=pr[i%4]; s0=int(i*bar*SR); grow=min(1.0,0.25+0.2*i)
        # octave bass
        for o in (-24,-12): add(L,s0,piano(mtof(root+ch[0]+o),bar*1.2),0.16); add(R,s0,piano(mtof(root+ch[0]+o),bar*1.2),0.16)
        # rolling 16th arpeggio, two octaves
        tones=[ch[0],ch[1],ch[2],ch[0]+12,ch[1]+12,ch[2]+12,ch[0]+12,ch[2]]
        for k in range(16):
            if i==0 and k<8: continue
            note=root+12+tones[k%8]; st=s0+int(k*beat/4*SR)
            vel=0.07*(1.15 if k%4==0 else 0.85)*(0.9+0.2*r.random())
            x=piano(mtof(note),beat*2); pan=0.3+0.4*((k%8)/7)
            add(L,st,x,vel*(1.3-pan)); add(R,st,x,vel*(0.7+pan))
        # strings swell from bar 2
        if i>=1:
            for j,c in enumerate(ch):
                x=strings(mtof(root+c),bar*1.15,bar*0.7); add(L,s0,x,0.028*grow*(1.1-0.1*j)); add(R,s0,x,0.028*grow*(0.9+0.1*j))
        # melody: long expressive notes from bar 2
        if i>=2:
            mel=[ch[2]+12,ch[1]+12] if i%2 else [ch[0]+24,ch[2]+12]
            for q,m in enumerate(mel):
                x=piano(mtof(root+12+m),bar); add(L,s0+int(q*2*beat*SR),x,0.12); add(R,s0+int(q*2*beat*SR)+300,x,0.11)
        # soft cinematic boom on bar downbeats after bar 1
        if i>=1:
            t=np.arange(int(1.2*SR))/SR; x=0.35*np.sin(2*np.pi*(38+30*np.exp(-t*8))*t)*np.exp(-t*3)
            add(L,s0,x); add(R,s0,x)
    out=[]
    for X,Y in ((L,R),(R,L)):
        Z=X.copy()
        for d,g in ((0.047,.42),(0.093,.36),(0.149,.3),(0.233,.24),(0.353,.18),(0.53,.12),(0.79,.07)):
            o=int(d*SR); Z[o:]+=g*Y[:-o]
        out.append(lp(Z,0.55))
    st=np.stack(out,1); fade=np.ones(n); fi=int(.5*SR); fo=int(1.6*SR); fade[:fi]=np.linspace(0,1,fi); fade[-fo:]=np.linspace(1,0,fo)
    st=np.tanh(st*fade[:,None]*1.25); st=st/np.max(np.abs(st))*0.82
    w=wave.open(path,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
if __name__=='__main__': make(int(sys.argv[1]),float(sys.argv[2]),sys.argv[3])
