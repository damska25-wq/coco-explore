import numpy as np
from scipy.signal import butter, lfilter
from scipy.io import wavfile
import sys
SR=44100; BPM=int(sys.argv[3]); B=60/BPM; BAR=4*B; NB=int(sys.argv[2]); T=NB*BAR+2
L=np.zeros(int(T*SR)); R=np.zeros(int(T*SR))
rng=np.random.default_rng(int(sys.argv[4]))
def lp(x,f,o=2): b,a=butter(o,f/(SR/2)); return lfilter(b,a,x)
def hp(x,f,o=2): b,a=butter(o,f/(SR/2),'high'); return lfilter(b,a,x)
def add(sig,t,g=1,pan=0):
    i=int(t*SR); n=min(len(sig),len(L)-i)
    if n<=0: return
    L[i:i+n]+=sig[:n]*g*(1-max(pan,0)); R[i:i+n]+=sig[:n]*g*(1+min(pan,0))
def env(n,a,d): t=np.arange(n)/SR; return np.minimum(t/a,1)*np.exp(-t/d)
def kick():
    n=int(.45*SR); t=np.arange(n)/SR; f=45+90*np.exp(-t*30); ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-t*7)*1.0 + 0.3*np.exp(-t*200)*rng.standard_normal(n)*0.2
def clap():
    n=int(.25*SR); x=hp(lp(rng.standard_normal(n),5000),900); return x*env(n,.002,.06)*0.5
def hat(open_=False):
    n=int((.18 if open_ else .05)*SR); x=hp(rng.standard_normal(n),7000,3); return x*env(n,.001,.06 if open_ else .015)*0.25
def note(m): return 440*2**((m-69)/12)
def saw(f,n,det=0):
    t=np.arange(n)/SR; out=0
    for d in ([-det,0,det] if det else [0]):
        out=out+2*((t*f*(1+d))%1)-1
    return out/(3 if det else 1)
# chords (vi IV I V in C): Am F C G ; one per bar
PR={'a':[(57,[57,60,64,69]),(53,[53,57,60,65]),(48,[52,55,60,64]),(55,[55,59,62,67])],'b':[(50,[50,53,57,62]),(55,[55,58,62,67]),(48,[48,52,55,60]),(53,[53,57,60,65])],'c':[(52,[52,55,59,64]),(48,[48,52,55,60]),(55,[55,59,62,67]),(50,[50,54,57,62])],'d':[(53,[53,57,60,65]),(55,[55,59,62,67]),(57,[57,60,64,69]),(52,[52,55,59,64])]}
prog=PR[sys.argv[5]]
kicks=[]
for bar in range(NB):
    t0=bar*BAR; root,ch=prog[bar%4]
    full = 1<=bar<NB-1
    drums = 1<=bar<NB-1 and bar not in (8,)
    # pad
    n=int(BAR*SR); pad=sum(saw(note(m),n,0.006) for m in ch); pad=lp(pad,1800 if full else 900)*0.06
    pad*=np.minimum(np.arange(n)/(SR*.3),1)*np.minimum((n-np.arange(n))/(SR*.3),1)
    add(pad,t0,1,0.2); add(np.roll(pad,800),t0,0.8,-0.2)
    if drums:
        for b in range(4):
            add(kick(),t0+b*B,0.9); kicks.append(t0+b*B)
            if b in (1,3): add(clap(),t0+b*B,1)
            for e in range(2):
                add(hat(open_=(e==1)),t0+b*B+e*B/2,0.9 if e else 0.6,0.3)
    else:
        for e in range(8): add(hat(),t0+e*B/2,0.4,0.3)
    if full:
        # bass offbeat 8ths
        for e in range(8):
            nn=int(B/2*0.9*SR); f=note(root-12)
            bs=lp(saw(f,nn),400+200*(e%2))*env(nn,.005,.18)*0.35
            add(bs,t0+e*B/2)
        # pluck arpeggio 16ths in last parts
        if bar>=4:
            arp=[ch[0]+12,ch[2]+12,ch[3]+12,ch[1]+24]
            for s in range(16):
                if bar>=10 or s%2==0:
                    nn=int(.25*SR); m=arp[s%4]
                    pl=lp(saw(note(m),nn),3500)*env(nn,.002,.09)*0.09
                    add(pl,t0+s*B/4,1,0.4 if s%2 else -0.4)
# sidechain ducking
duck=np.ones(len(L))
for k in kicks:
    i=int(k*SR); n=int(.3*SR); seg=1-0.5*np.exp(-np.arange(n)/SR/0.08)
    duck[i:i+n]=np.minimum(duck[i:i+n],seg[:len(duck[i:i+n])])
L*=duck; R*=duck
# simple stereo delay reverb
for d,g in ((0.375,0.22),(0.75,0.12)):
    s=int(d*SR); L[s:]+=0.0; L2=np.copy(L); R2=np.copy(R); L[s:]+=R2[:-s]*g; R[s:]+=L2[:-s]*g
st=np.stack([L,R],1); st/=np.max(np.abs(st))*1.05
st=np.tanh(st*1.4)/np.tanh(1.4)
fade=int(2.5*SR); st[-fade:]*=np.linspace(1,0,fade)[:,None]
wavfile.write(sys.argv[1],SR,(st*32000).astype(np.int16))
print(len(st)/SR)
