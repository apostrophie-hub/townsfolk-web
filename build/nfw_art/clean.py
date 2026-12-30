import cv2,numpy as np
a=cv2.imread('/home/user/nfw/pl/The_Arcade_-_Nashville__TN.jpg')
g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)
d=cv2.fastNlMeansDenoising(g,None,24,5,25); d=cv2.addWeighted(d,.94,g,.06,0)
f=d.astype(np.float32); H,W=f.shape; HZ,VX=600.,645.
Y,X=np.mgrid[0:H,0:W].astype(np.float32)
# near can: borrow the floor of the same row, moved by a fixed distance in the plan of the floor
def lum(y0,y1,x0,x1): return f[y0:y1,x0:x1]
sh=1.12; sx=X+sh*(Y-HZ); b=cv2.remap(f,sx,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
b2=cv2.GaussianBlur(b,(0,0),30)
# light of the left side: goes down from the free floor (x 520) to the dark shop front (x 390)
row=np.arange(H); L1=np.array([np.median(f[max(0,y-6):y+7,512:535]) for y in row]); L0=np.array([np.median(f[max(0,y-6):y+7,360:392]) for y in row])
t=np.clip((X-396)/(512-396),0,1); t=t*t*(3-2*t); tgt=L0[:,None]*(1-t)+L1[:,None]*t
fill=b*np.clip(tgt/np.maximum(b2,8),.1,1.6)
m=np.zeros((H,W),np.float32); cv2.rectangle(m,(394,650),(512,H),1,-1); m=cv2.GaussianBlur(m,(0,0),3)
f=f*(1-m)+fill*m
# far can
f8=f.clip(0,255).astype(np.uint8); mm=np.zeros((H,W),np.uint8); mm[622:660,606:634]=255; f8=cv2.inpaint(f8,mm,4,cv2.INPAINT_TELEA); 
# sign face
s=np.zeros((H,W),np.uint8); cv2.fillConvexPoly(s,np.array([[752,260],[944,258],[946,369],[752,372]]),255); f8[s>0]=26
cv2.imwrite('clean.png',f8); cv2.imwrite('/tmp/s.jpg',f8)
