import sys,numpy as np
from scipy.signal import butter,lfilter
from scipy.io import wavfile
out,T,BPM,seed,pk=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
SR=44100;B=60/BPM;BAR=4*B;NB=int(np.ceil((T+2)/BAR))+1
N=int((NB*BAR+3)*SR);L=np.zeros(N);R=np.zeros(N);rng=np.random.default_rng(seed)
def lp(x,f,o=2):b,a=butter(o,min(f,SR/2-100)/(SR/2));return lfilter(b,a,x)
def hp(x,f,o=2):b,a=butter(o,f/(SR/2),'high');return lfilter(b,a,x)
def bp(x,f1,f2):b,a=butter(2,[f1/(SR/2),f2/(SR/2)],'band');return lfilter(b,a,x)
def add(sig,t,g=1,pan=0,buf=None):
    i=int(t*SR);n=min(len(sig),N-i)
    if n<=0:return
    if buf is not None: buf[0][i:i+n]+=sig[:n]*g*(1-max(pan,0));buf[1][i:i+n]+=sig[:n]*g*(1+min(pan,0));return
    L[i:i+n]+=sig[:n]*g*(1-max(pan,0));R[i:i+n]+=sig[:n]*g*(1+min(pan,0))
def env(n,a,d):t=np.arange(n)/SR;return np.minimum(t/a,1)*np.exp(-t/d)
def hz(m):return 440*2**((m-69)/12)
def kick():
    n=int(.5*SR);t=np.arange(n)/SR;f=42+70*np.exp(-t*25);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*6)
def rim():
    n=int(.12*SR);t=np.arange(n)/SR;x=np.sin(2*np.pi*1700*t)*np.exp(-t*60)*.5+bp(rng.standard_normal(n),1500,6000)*np.exp(-t*45)*.6;return x*.55
def hat(o=False):
    n=int((.2 if o else .05)*SR);return hp(rng.standard_normal(n),7500,3)*env(n,.001,.07 if o else .012)*.18
def skankv(ch,n):
    t=np.arange(n)/SR;x=sum(np.sign(np.sin(2*np.pi*hz(m+12)*t))*.5+2*((t*hz(m+12))%1)-1 for m in ch)/len(ch)
    return bp(x,500,3800)*env(n,.002,.05)*.35
def organ(ch,n):
    t=np.arange(n)/SR;x=sum(np.sin(2*np.pi*hz(m)*t)+.5*np.sin(4*np.pi*hz(m)*t)+.25*np.sin(6*np.pi*hz(m)*t) for m in ch)/len(ch)
    return x*env(n,.004,.09)*.09
def bass(m,n):
    t=np.arange(n)/SR;x=np.sin(2*np.pi*hz(m)*t)+.25*np.sin(4*np.pi*hz(m)*t);e=np.minimum(t/.01,1)*np.minimum((n-np.arange(n))/(SR*.03),1)
    return np.tanh(1.6*x)*e*.42
def lead(m,n):
    t=np.arange(n)/SR;v=1+.004*np.sin(2*np.pi*5.5*t)*np.minimum(t/.25,1);ph=2*np.pi*np.cumsum(hz(m)*v)/SR
    x=np.sin(ph)+.3*np.sin(2*ph)+.1*np.sin(3*ph);e=np.minimum(t/.04,1)*np.minimum((n-np.arange(n))/(SR*.12),1)
    return x*e*.085
PR={'a':[(45,[57,60,64,67]),(50,[57,62,66,69])],           # Am7 D
    'b':[(43,[55,59,62,66]),(48,[55,60,64,67]),(50,[57,62,66,69]),(48,[55,60,64,67])], # G C D C
    'c':[(52,[55,59,62,64]),(45,[57,60,64,67])],           # Em7 Am7
    'd':[(48,[55,60,64,67]),(53,[57,60,65,69]),(55,[55,59,62,67]),(53,[57,60,65,69])]} # C F G F
prog=PR[pk]
sk=[np.zeros(N),np.zeros(N)]
bpat=[(0,0,1.5),(1.5,7,.5),(2,12,.75),(3,7,.5),(3.5,0,.5)]  # beat offset, interval, length(beats)
scale_off=[0,3,5,7,10,12]
for bar in range(NB):
    t0=bar*BAR;root,ch=prog[bar%len(prog)]
    intro=False;outro=bar>=NB-2
    sw=lambda b:b+(0.06*B if (b*2)%2==1 else 0)
    if not intro:
        add(kick(),t0+2*B,.9);add(rim(),t0+2*B,.9,-.15)
        if bar%4==3: add(rim(),t0+3.5*B,.5,-.15)
    for e in range(8):
        bb=e/2;add(hat(o=(e==7 and bar%2)),t0+sw(bb)*1,.9 if e%2 else .5,.35)
    for b in (1,3):
        add(skankv(ch,int(.16*SR)),t0+b*B,1,.25,buf=sk)
    if not intro:
        for e in range(8):
            if e%2==1: add(organ(ch,int(.18*SR)),t0+sw(e/2),1,-.3)
        for off,iv,ln in bpat:
            add(bass(root-12+iv,int(ln*B*SR*.92)),t0+off*B)
    if bar>=3 and not outro and bar%2==1:
        mel=rng.choice(scale_off,4)
        for j,(bo,ln) in enumerate([(0.5,1),(1.5,.5),(2,1),(3,1)]):
            add(lead(root+12+int(mel[j]) if root<50 else root+int(mel[j]),int(ln*B*SR)),t0+bo*B,1,.1)
# dub delay on skank
for d,g in ((.75*B,.45),(1.5*B,.25),(2.25*B,.12)):
    s=int(d*SR);sk[0][s:]+=0;L[s:]+=lp(sk[1][:-s],2500)*g;R[s:]+=lp(sk[0][:-s],2500)*g
L+=sk[0];R+=sk[1]
st=np.stack([L,R],1);st/=np.max(np.abs(st))*1.05;st=np.tanh(st*1.3)/np.tanh(1.3)
st=st[:int((T+0.5)*SR)];f=int(2.5*SR);st[-f:]*=np.linspace(1,0,f)[:,None]
wavfile.write(out,SR,(st*31000).astype(np.int16))
