# efeitos (sem musica): subida no escurecer, BUM em 7,0 s e 'whoosh' curto nos cortes
import numpy as np, wave, sys
sr=48000; T=28.5; n=int(sr*T); o=np.zeros((n,2)); r=np.random.default_rng(3)
def lp(x,f):
    X=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/sr); return np.fft.irfft(X/(1+(q/f)**4),len(x))
def add(x,t,g):
    i=int(t*sr); x=x[:n-i]; o[i:i+len(x),0]+=g*x; o[i:i+len(x),1]+=g*x
m=int(1.1*sr); t=np.arange(m)/sr
add(lp(r.normal(size=m),2600)*(t/1.1)**3,5.9,.45)
m=int(3*sr); t=np.arange(m)/sr
f=38+75*np.exp(-t*9); add(np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*1.7),7.0,.85)
add(np.tanh(3*np.sin(2*np.pi*np.cumsum(f*2)/sr))*np.exp(-t*5),7.0,.28)
add(lp(r.normal(size=m),900)*np.exp(-t*3.2),7.0,1.1); add(r.normal(size=m)*np.exp(-t*28),7.0,.3)
m=int(.5*sr); t=np.arange(m)/sr
for c in (11,15,19,22.5,26):
    add(lp(r.normal(size=m),3500)*np.exp(-((t-.25)/.09)**2),c-.25,.22)
    u=np.arange(int(.6*sr))/sr; add(np.sin(2*np.pi*(48*u+4*(1-np.exp(-u*12))))*np.exp(-u*7),c,.35)
k=min(1,.84/np.abs(o).max()) if np.abs(o).max()>.84 else 1
o=np.tanh(o*1.1)*.8
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((o*32767).astype('<i2').tobytes())
