"""stained glass, drawn by us: tall pointed windows in evening colors"""
import numpy as np,cv2,sys
sys.path.insert(0,'/home/user/nfw')
R=np.random.default_rng(7)
def grad(t,P,C): return np.stack([np.interp(t,P,[c[i] for c in C]) for i in range(3)],-1)
IND,VIO,ROS,COR,AMB,GLD=[np.array(c)/255 for c in((28,30,110),(98,38,150),(226,40,120),(255,96,72),(255,160,58),(255,222,140))]
def lancet(W,H):        # mask of a pointed arch, W wide, H high
    Y,X=np.mgrid[0:H,0:W].astype(np.float32); s=W*1.12; h=np.sqrt(max(s*s-(s-W/2)**2,1)); top=h
    a=(np.hypot(X-(W-s),(Y-top))<s)&(np.hypot(X-s,(Y-top))<s); return np.where(Y<top,a,True)
def panes(H,W,cell,seed):
    """small panes with a lead line between them"""
    r=np.random.default_rng(seed); Y,X=np.mgrid[0:H,0:W].astype(np.float32); u=(X/cell+Y/(cell*1.55)); v=(X/cell-Y/(cell*1.55)); iu,iv=np.floor(u),np.floor(v); fu,fv=u-iu,v-iv; d=np.minimum(np.minimum(fu,1-fu),np.minimum(fv,1-fv)); lead=np.clip((d-.035)/.03,0,1)
    n=r.random((400,400)); k=n[(iu.astype(int)%400),(iv.astype(int)%400)]; return lead,k
def side(W=420,H=1180):
    m=lancet(W,H).astype(np.uint8); D=cv2.distanceTransform(np.pad(m,1),cv2.DIST_L2,5)[1:-1,1:-1]; Y,X=np.mgrid[0:H,0:W].astype(np.float32); t=Y/H; lead,k=panes(H,W,62,3); c=grad(np.clip(t+(k-.5)*.34,0,1),[0,.22,.48,.72,1],[IND,VIO,ROS,COR,AMB]); c*= (.62+.7*k)[...,None]; c*=(.12+.88*lead)[...,None]
    b=(D>16)&(D<52); seg=np.floor((Y+X*.0)/58).astype(int); kb=R.random(200)[seg%200]; bc=grad(kb,[0,.5,1],[AMB,GLD,ROS])*(.12+.88*np.clip((np.abs(((Y/58)%1)-.5)<.45),0,1))[...,None]; c=np.where(b[...,None],bc,c); line=((D>12)&(D<=17))|((D>51)&(D<=57))|(np.abs(X-W/2)<5)|(np.abs((Y/H*5)%1-.02)<.008); c[line&(D>0)]*=.05
    # a plain flower in the middle of each part
    for cy in np.arange(.30,1,.2):
        for a in range(8):
            q=a*np.pi/4; cx_,cy_=W/2+np.cos(q)*56,H*cy+np.sin(q)*56; e=np.hypot(X-cx_,Y-cy_)<30; c[e]=(GLD if a%2 else ROS)*1.0; ring=np.abs(np.hypot(X-cx_,Y-cy_)-30)<3.2; c[ring]*=.05
        e=np.hypot(X-W/2,Y-H*cy)<25; c[e]=AMB*1.1; c[np.abs(np.hypot(X-W/2,Y-H*cy)-25)<3.2]*=.05
    a=np.where(D>0,1,0); a=np.where((D>0)&(D<=12),0,a); return c,a
def front(W=1500,H=2300):
    """the big window at the far end: five tall lights and a wheel above them"""
    c=np.zeros((H,W,3)); a=np.zeros((H,W)); M=lancet(W,H); Y,X=np.mgrid[0:H,0:W].astype(np.float32); n=5; g=26; w=(W-g*(n+1))/n
    for i in range(n):
        x0=int(g+i*(w+g)); hh=int(H*(.60+.10*(1-abs(i-2)/2))); ww=int(w); L=lancet(ww,hh); D=cv2.distanceTransform(np.pad(L.astype(np.uint8),1),cv2.DIST_L2,5)[1:-1,1:-1]; yy,xx=np.mgrid[0:hh,0:ww].astype(np.float32); y0=H-hh-g; t=(yy+y0)/H; lead,k=panes(hh,ww,50,11+i); cc=grad(np.clip((t-.30)/.70+(k-.5)*.26,0,1),[0,.25,.5,.75,1],[VIO,ROS,COR,AMB,GLD])*(.6+.75*k)[...,None]*(.10+.90*lead)[...,None]
        b=(D>8)&(D<34); seg=np.floor(yy/44).astype(int); kb=np.random.default_rng(i).random(300)[seg%300]; cc=np.where(b[...,None],grad(kb,[0,.5,1],[ROS,GLD,VIO])*np.where(np.abs((yy/44)%1-.5)<.44,1,.08)[...,None],cc); cc[((D>33)&(D<38))]*=.05
        for cy in np.arange(.24,.99,.15):
            for q in range(6): e=np.hypot(xx-ww/2-np.cos(q*np.pi/3)*42,yy-hh*cy-np.sin(q*np.pi/3)*42); cc[e<23]=GLD if q%2 else ROS*1.1; cc[np.abs(e-23)<2.6]*=.05
            e=np.hypot(xx-ww/2,yy-hh*cy); cc[e<19]=IND*2; cc[np.abs(e-19)<2.6]*=.05
        ok=L&(D>4); s=(slice(y0,y0+hh),slice(x0,x0+ww)); c[s][ok]=cc[ok]; a[s][ok]=1
    # the wheel
    cx,cy,r=W/2,H*.185,W*.185; d=np.hypot(X-cx,Y-cy); th=np.arctan2(Y-cy,X-cx); w_=(d<r); pet=np.abs(((th/(2*np.pi)*16)%1)-.5); k=np.random.default_rng(5).random(64); z=np.floor(d/r*5).astype(int); kk=k[((np.floor((th/(2*np.pi)*16))).astype(int)%16+z*16)%64]; col=grad(np.clip(d/r+(kk-.5)*.3,0,1),[0,.35,.7,1],[GLD,COR,ROS,VIO])*(.7+.6*kk)[...,None]; ld=(pet>.46)|(np.abs((d/r*5)%1-.5)>.46); col[ld]*=.05; c[w_]=col[w_]; a[w_]=1
    for sx in(-1,1):     # two small lights beside the wheel
        ex=np.hypot(X-(cx+sx*W*.275),Y-H*.285); q=ex<W*.066; kk2=(np.arctan2(Y-H*.285,X-(cx+sx*W*.275))/(2*np.pi)*8)%1; c[q]=np.where((np.abs(kk2-.5)>.45)[...,None],ROS*.05,ROS*1.05)[q]; a[q]=1; q2=ex<W*.024; c[q2]=GLD; 
    a=a*M; return c,a
def save(n,c,a): o=np.dstack([np.clip(c,0,1)[...,::-1]*255,a*255]).astype(np.uint8); cv2.imwrite(n,o)
if __name__=='__main__':
    save('side.png',*side()); save('front.png',*front())
    from comp import tex
    L=30; t=tex([('THU',1.50,3.75,.10)],L); t=cv2.resize(t,(1000,L*500),interpolation=cv2.INTER_AREA); t[:,14:44]=255; t[:,-44:-14]=255; cv2.imwrite('run.png',t)
    b=np.zeros((1200,1700,3),np.uint8); f=cv2.resize(cv2.imread('front.png'),(780,1196)); b[:1196,:780]=f; s=cv2.imread('side.png'); b[:1180,800:1220]=s; b[:1200,1240:1700]=cv2.cvtColor(cv2.resize(t[-3000:],(460,1200)),cv2.COLOR_GRAY2BGR); cv2.imwrite('/tmp/s.jpg',b)
