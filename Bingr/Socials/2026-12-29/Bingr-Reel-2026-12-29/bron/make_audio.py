# Zelfgemaakte beat (geen samples, geen auteursrechtelijke muziek): kick, hat, bas, pad, whooshes op de sneden.
import numpy as np, wave, sys
SR=44100; DUR=30; N=SR*DUR; BPM=120; B=60/BPM
rng=np.random.default_rng(7)
y=np.zeros(N)
def add(t0,sig,g=1.0):
    i=int(t0*SR); 
    if i>=N: return
    e=min(N,i+len(sig)); y[i:e]+=g*sig[:e-i]
def kick():
    t=np.arange(int(.35*SR))/SR; f=120*np.exp(-t*18)+45
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)
def hat():
    t=np.arange(int(.06*SR))/SR; n=rng.standard_normal(len(t)); n=np.diff(n,prepend=0)
    return n*np.exp(-t*70)
def clap():
    t=np.arange(int(.18*SR))/SR; n=rng.standard_normal(len(t)); return n*np.exp(-t*22)
def bass(f,d):
    t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t*3)*np.minimum(1,t*80)
def pad(freqs,d):
    t=np.arange(int(d*SR))/SR; s=sum(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.005*t) for f in freqs)/len(freqs)
    env=np.minimum(1,t/.4)*np.minimum(1,(d-t)/.4); return s*env
def whoosh(d=.5):
    t=np.arange(int(d*SR))/SR; n=rng.standard_normal(len(t))
    # simple moving-average lowpass swept via cumulative blend
    k=np.cumsum(n); lp=(k[40:]-k[:-40])/40; lp=np.pad(lp,(0,40))
    return lp*np.sin(np.pi*t/d)**2*0.25
kk=kick(); hh=hat(); cc=clap()
beats=int(DUR/B)
roots=[55,55,43.65,49]  # A1 A1 F1 G1 per 2 bars? per bar
for b in range(beats):
    t=b*B
    if t>=2.0 or True:
        add(t,kk,.9)
    add(t+B/2,hh,.18)
    if b%2==1: add(t,cc,.16)
    bar=b//4
    if b%2==0 and t>=1.0: add(t,bass(roots[bar%4],B*.9),.35)
for bar in range(DUR//2):
    ch=[[220,261.6,329.6],[220,261.6,329.6],[174.6,220,261.6],[196,246.9,293.7]][bar%4]
    add(bar*2.0,pad(ch,2.0),.10)
CUTS=[3,7,11,15,18.5,21.5,25,27]
for c in CUTS: add(c-.3,whoosh(.5),1.0)
add(0,whoosh(.3),.5)
# tail fade
f=np.ones(N); fi=int(1.0*SR); f[-fi:]=np.linspace(1,0,fi); y*=f
y=np.tanh(y*1.1)*0.7
pcm=(y*32767).astype(np.int16)
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
