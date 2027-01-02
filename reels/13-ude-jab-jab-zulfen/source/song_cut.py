import soundfile as sf,numpy as np,subprocess
import sys; f=sys.argv[1]   # the song file (not stored here)
subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-ar','44100','full.wav'])
x,s=sf.read('full.wav'); x=x if x.ndim>1 else x[:,None]
S=[(45.72,52.44),(56.30,59.82),(66.42,69.98),(214.44,221.0),(228.48,234.88),(270.36,276.94),(283.95,295.9)]
mono=x.mean(1)
def env(a,n=.25):  # short energy profile round a cut
    i=int(a*s); w=mono[i-int(n*s):i+int(n*s)]; h=s//200; return np.log1p(50*np.abs(w[:len(w)//h*h]).reshape(-1,h).mean(1))
out=None;xf=int(.03*s);T=0;B=[]
for k,(a,b) in enumerate(S):
    if out is not None:
        pb=S[k-1][1]; best=max((np.corrcoef(env(pb),env(a+d))[0,1]-abs(d)*1.5,d) for d in np.arange(-.08,.081,.005)); a+=best[1]; print('join',k,'shift',round(best[1],3),'match',round(best[0],2))
    seg=x[int(a*s)-xf:int(b*s)+xf].copy(); r=np.linspace(0,1,2*xf)[:,None]
    if out is None: seg=seg[xf:]; B.append((0,a))
    else: B.append((len(out)/s-xf/s,a)); seg[:2*xf]=seg[:2*xf]*np.sqrt(r)+out[-2*xf:]*np.sqrt(1-r); out=out[:-2*xf]
    out=seg if out is None else np.concatenate([out,seg])
n=int(1.0*s); out[-n:]*=np.linspace(1,0,n)[:,None]**1.0 if len(out)/s>0 else 1
sf.write('cut.wav',out,s); print(len(out)/s,[(round(float(p),2),round(float(q),2)) for p,q in B])
