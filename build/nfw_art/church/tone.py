import sys,os; os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import cv2,numpy as np
from PIL import Image
a=np.load(sys.argv[1]).astype(np.float32); H,W=a.shape[:2]; ex=float(sys.argv[3]) if len(sys.argv)>3 else 1.0; a=np.nan_to_num(a)*ex
k=W/1920
m=a.max(-1,keepdims=True); b=a*np.minimum(1,14/np.maximum(m,1e-6)); hi=b*np.clip((b.max(-1,keepdims=True)-1.1)/1.5,0,1)              # light that spills in the lens and in the haze
gl=sum(cv2.GaussianBlur(hi,(0,0),s*k)*w for s,w in((4,.16),(14,.13),(46,.10),(140,.05))); a=a+gl
L=a.max(-1,keepdims=True); t=np.where(L<.55,L,.55+.45*(1-np.exp(-(L-.55)/.45*.8))); a=a*t/np.maximum(L,1e-6); w=np.clip((L-1.6)/6,0,1)**.7; a=a*(1-w)+w*np.array([1,.97,.90])*np.minimum(t+.05,1)
s=np.where(a<=.0031308,a*12.92,1.055*np.maximum(a,1e-6)**(1/2.4)-.055); g=s@np.array([.3,.59,.11]); s=g[...,None]+(s-g[...,None])*1.16; s=np.clip((s-.035)/.965,0,1); s=s*.55+(s*s*(3-2*s))*.45; s=s+np.random.default_rng(1).normal(0,.006,(H,W))[...,None]
Image.fromarray((np.clip(s,0,1)*255).astype('uint8')).save(sys.argv[2],quality=95)
