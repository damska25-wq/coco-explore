import numpy as np, sys
from scipy.signal import butter, lfilter
from scipy.io import wavfile
SR=44100; BPM=108; B=60/BPM; S16=B/4; BAR=4*B; DUR=float(sys.argv[2]); NB=int(np.ceil(DUR/BAR))+1
N=int((NB*BAR+2)*SR); L=np.zeros(N); R=np.zeros(N); rng=np.random.default_rng(41)
def lp(x,f,o=2): b,a=butter(o,min(f,SR/2-100)/(SR/2)); return lfilter(b,a,x)
def hp(x,f,o=2): b,a=butter(o,f/(SR/2),'high'); return lfilter(b,a,x)
def bp(x,lo,hi): b,a=butter(2,[lo/(SR/2),hi/(SR/2)],'band'); return lfilter(b,a,x)
def add(s,t,g=1,pan=0):
    i=int(t*SR); n=min(len(s),N-i)
    if n>0: L[i:i+n]+=s[:n]*g*(1-max(pan,0)); R[i:i+n]+=s[:n]*g*(1+min(pan,0))
def nf(m): return 440*2**((m-69)/12)
def kick():
    n=int(.35*SR); t=np.arange(n)/SR; f=48+110*np.exp(-t*35); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)*.9
def snare():
    n=int(.22*SR); t=np.arange(n)/SR; return (np.sin(2*np.pi*190*t)*np.exp(-t*30)*.5+bp(rng.standard_normal(n),1500,8000)*np.exp(-t*22))*.45
def ghost(): return snare()*.25
def hat(o=False):
    n=int((.16 if o else .035)*SR); return hp(rng.standard_normal(n),8000,3)*np.exp(-np.arange(n)/SR*(18 if o else 90))*.16
def bass(m,dur,acc=1):
    n=int(dur*SR); t=np.arange(n)/SR; f=nf(m); x=2*((t*f)%1)-1
    x=lp(x,300+1200*np.exp(-0))[:n]; x=lp(2*((t*f)%1)-1,900)*np.exp(-t*6)+np.sin(2*np.pi*f*t)*.6
    return x*np.minimum(t/.004,1)*np.minimum((n-np.arange(n))/(SR*.01),1)*.33*acc
def gtr(ms,dur):
    n=int(dur*SR); t=np.arange(n)/SR; x=sum(2*((t*nf(m))%1)-1 for m in ms)
    return bp(x,700,3200)*np.exp(-t*30)*.05
def horn(ms,dur):
    n=int(dur*SR); t=np.arange(n)/SR; x=sum(2*((t*nf(m)*(1+.003*np.sin(2*np.pi*5*t)))%1)-1 for m in ms)
    e=np.minimum(t/.02,1)*np.exp(-t*4); return lp(x,2800)*e*.045
# Em7 - A7 vamp (funk), 2 bars each
CH={0:[65,69,72,76],1:[64,67,70,74]}; RT={0:41,1:48}
BP=[(0,0,1),(0.75,0,.6),(1.5,12,.8),(2,0,.9),(2.75,10,.7),(3.25,7,.8),(3.5,5,.6)]
GP=[1,3,5,6,9,11,13,14]
HP=[(3.5,[77,81,84])]
for bar in range(NB):
    t0=bar*BAR; k=(bar//2)%2; c=CH[k]; r=RT[k]
    drums = bar>=1
    for s in GP: add(gtr(c,S16*.8),t0+s*S16,1,.35)
    if drums:
        for b in (0,1.5,2.5): add(kick(),t0+b*B,1)
        for b in (1,3): add(snare(),t0+b*B,1,-.05)
        for g in (1.75,3.25,3.75): add(ghost(),t0+g*B,1,-.05)
        for s in range(16): add(hat(s==14),t0+s*S16,.9 if s%2 else .55,.25)
        for b,sm,a in BP: add(bass(r+sm,S16*1.7,a),t0+b*B)
    if bar>=3 and bar%2==1:
        for b,ms in HP: add(horn(ms,.35),t0+b*B,1,-.3); add(horn([m+2 for m in ms],.3),t0+(b+.25)*B+S16,1,-.3)
n=int(DUR*SR); Lc=L[:n].copy(); Rc=R[:n].copy(); f=np.ones(n); fi=int(.2*SR); fo=int(2.5*SR)
f[:fi]=np.linspace(0,1,fi); f[-fo:]=np.linspace(1,0,fo)
st=np.stack([Lc*f,Rc*f],1); st=np.tanh(st/np.abs(st).max()*1.6); st/=np.abs(st).max()*1.1
wavfile.write(sys.argv[1],SR,(st*32767).astype(np.int16))
