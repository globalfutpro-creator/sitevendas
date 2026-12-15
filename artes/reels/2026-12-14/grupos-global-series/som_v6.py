# mix v6: som_v6.py musica.mp3 saida.wav · musica a partir de 22,44 s (drop 29,44 s -> 7,0 s do video)
import numpy as np, subprocess, sys, wave
sr=48000; T=28.8; n=int(sr*T)
raw=subprocess.run(['ffmpeg','-v','error','-ss','22.44','-i',sys.argv[1],'-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout
m=np.frombuffer(raw,'f4').reshape(-1,2).astype(float)[:n]; m=np.vstack([m,np.zeros((n-len(m),2))]); o=m*.8
f=int(.04*sr); o[:f]*=np.linspace(0,1,f)[:,None]
r=np.random.default_rng(3)
# cauda de reverb so no golpe final (26,2 s)
a=int(26.15*sr); L=int(2.6*sr); t=np.arange(L)/sr
for c in (0,1):
    ir=r.normal(size=L)*np.exp(-t*2.6); ir/=np.sqrt((ir**2).sum()); s=np.zeros(n-a); k=int(.9*sr); s[:k]=m[a:a+k,c]
    N=2**18; w=np.fft.irfft(np.fft.rfft(s,N)*np.fft.rfft(ir,N),N)[:n-a]
    X=np.fft.rfft(w); q=np.fft.rfftfreq(len(w),1/sr); w=np.fft.irfft(X/(1+(q/5000)**4),len(w)); o[a:,c]+=.3*w
o[-int(.5*sr):]*=np.linspace(1,0,int(.5*sr))[:,None]
def lp(x,f):
    X=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/sr); return np.fft.irfft(X/(1+(q/f)**4),len(x))
def add(x,t0,g): i=int(t0*sr); x=x[:n-i]; o[i:i+len(x)]+=g*x[:,None]
L=int(1.6*sr); t=np.arange(L)/sr
add(lp(r.normal(size=L),1200)*np.exp(-t*4),7.0,.75); f=34+60*np.exp(-t*10); add(np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*3),7.0,.3)
L=int(.5*sr); t=np.arange(L)/sr
for c in (11.8,15.4,19.0,22.6,26.2): add(lp(r.normal(size=L),3800)*np.exp(-((t-.25)/.08)**2),c-.25,.12)
o/=max(1,np.abs(o).max()/.98)
w=wave.open(sys.argv[2],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(o,-1,1)*32767).astype('<i2').tobytes())
