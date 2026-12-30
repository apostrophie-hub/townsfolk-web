"""One pink runway, laid in perspective through real photographs of Nashville.
A scene gives the edges of the runway row by row. Depth comes from the horizon: distance = k / (y - horizon).
The pink takes the light of the ground under it, a soft reflection of what stands behind it, and a row of bulbs on each side."""
import numpy as np,cv2,sys
from PIL import Image,ImageDraw,ImageFont
PINK=np.array([228,14,98],np.float32)/255
F='/home/user/nfw/fonts/sofia900.ttf'
def tex(words,L,gap=.0,TW=1000):
    """flat runway seen from above. 1 unit wide, L units long. words: [(text, v0, v1)] in units from the near end (0) to the far end (L)"""
    H=int(L*TW); a=np.zeros((H,TW),np.uint8)
    for t,v0,v1,*m in words:
        mg=m[0] if m else .13
        f=ImageFont.truetype(F,900); b=f.getbbox(t); im=Image.new('L',(b[2]-b[0],b[3]-b[1])); ImageDraw.Draw(im).text((-b[0],-b[1]),t,fill=255,font=f)
        w=int(TW*(1-2*mg)); h=int((v1-v0)*TW); im=np.asarray(im.resize((w,h),1)); y=H-int(v1*TW); x=int(TW*mg); a[max(0,y):y+h,x:x+w]=im[max(0,-y):H-y][:a[max(0,y):y+h].shape[0]]
    return a
def run(img,rows,horizon,k,words,L,shade='day',refl=.22,cream=(1,.965,.88),occ=None,bulb=1.0,step=None,near=None,gain=1.0,edge=.018,keep=.35,blur=31,only=False,bulbgap=.45):
    """rows: [(y,xl,xr)], top to bottom. step: optional (y0,y1,vlen): rows y0..y1 are steps, with even spacing"""
    im=np.asarray(img.convert('RGB'),np.float32)/255; H,W=im.shape[:2]; R=np.array(sorted(rows),np.float32); ys=np.arange(H,dtype=np.float32)
    xl=np.interp(ys,R[:,0],R[:,1]); xr=np.interp(ys,R[:,0],R[:,2]); y0,y1=R[0,0],R[-1,0]
    dist=k/np.maximum(ys-horizon,1e-3)                        # far = large
    if step:
        a,b,ln=step; base=k/max(b-horizon,1); s=(ys>=a)&(ys<=b); dist=np.where(s,base+(b-ys)/(b-a)*ln,dist); dist=np.where(ys<a,base+ln+(k/np.maximum(ys-horizon,1e-3)-k/max(a-horizon,1)),dist)
    d0=k/max((near or H-1)-horizon,1); v=dist-d0              # 0 at the bottom edge
    X,Y=np.meshgrid(np.arange(W,dtype=np.float32),ys); u=(X-xl[:,None])/np.maximum(xr-xl,1)[:,None]; V=np.repeat(v[:,None],W,1).astype(np.float32)
    px=np.maximum(xr-xl,1)[:,None]
    aa=np.clip(np.minimum(u,1-u)*px+.5,0,1)*((Y>=y0)&(Y<=y1)); 
    if occ is not None: aa=aa*(1-occ)
    T=tex(words,min(L,24)); TH=T.shape[0]; s=cv2.remap(cv2.GaussianBlur(T,(0,0),1.2),(u*999).astype(np.float32),(TH-1-np.clip(V,-2,30)*1000).astype(np.float32),cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderValue=0).astype(np.float32)/255
    # soften the far letters, where many texture rows fall in one pixel
    lum=im@np.array([.3,.59,.11],np.float32); low=cv2.GaussianBlur(lum,(0,0),blur)
    if shade=='day':
        # light of the ground, taken inside the runway only
        m=(aa>0.02).astype(np.float32); g=cv2.GaussianBlur(lum*m,(0,0),blur)/np.maximum(cv2.GaussianBlur(m,(0,0),blur),1e-3); ref=np.percentile(lum[m>0],80); lt=np.clip(g/ref,.35,1.25); det=np.clip(1+keep*(lum-g)/np.maximum(g,.12),.5,1.5); L_=(lt*det*gain)[...,None]
        col=PINK*L_*1.08
    else:                                                   # night road: the headlights stay, in pink
        t=np.clip(lum,0,1)[...,None]; col=PINK*(.60+.55*t**.9)*gain+np.array([.62,.60,.50],np.float32)*(t**2.4)*.72
        L_=np.clip(.80+.4*t,0,1.1)*gain
    cr=np.array(cream,np.float32)*np.clip(L_,.3,1.12)
    # gloss: the picture above the far end, upside down
    fl=np.clip((2*y0-Y),0,H-1).astype(np.float32); rf=cv2.remap(cv2.GaussianBlur(im,(0,0),7),X,fl,cv2.INTER_LINEAR); fade=np.clip(1-(Y-y0)/max(y1-y0,1),0,1)**.8
    e=np.clip((edge-np.minimum(u,1-u))/.004,0,1); s=np.maximum(s,e*.92)[...,None]
    col=col*(1-s)+cr*s; col=col+rf*(refl*(.35+.65*fade))[...,None]*(1-s*.5)
    # a thin shadow beside the runway, so that it sits on the ground
    sh=np.clip(1-np.abs(np.maximum(-u,u-1))*14,0,1)*((u<0)|(u>1))*((Y>=y0+2)&(Y<=y1)); 
    if occ is not None: sh=sh*(1-occ)
    out=im*(1-.45*sh[...,None]); out=out*(1-aa[...,None])+np.clip(col,0,1.2)*aa[...,None]
    # bulbs
    if bulb:
        gl=np.zeros_like(out); n=0
        for j in range(int(L/bulbgap)+1):
            vv=.12+j*bulbgap; i=np.where(v<=vv)[0]
            if not len(i): continue
            y=i[0]
            if y<y0+1 or y>y1: continue
            w=xr[y]-xl[y]; r=w*.011*bulb
            for x in (xl[y]-w*.012,xr[y]+w*.012):
                if occ is not None and 0<=int(x)<W and occ[int(y),int(x)]>.5: continue
                R_=max(r,.7); q=int(R_*9)+2; xi,yi=int(x),int(y-R_); a,b,c,d=max(0,xi-q),min(W,xi+q+1),max(0,yi-q),min(H,yi+q+1)
                if a>=b or c>=d: continue
                yy,xx=np.mgrid[c:d,a:b]; D=np.hypot(xx-x,yy-(y-R_)); core=np.clip(R_+.5-D,0,1); halo=np.exp(-(D/(R_*2.6))**2)*.55
                gl[c:d,a:b]=np.maximum(gl[c:d,a:b],(core[...,None]*np.array([1,.97,.86])+halo[...,None]*np.array([1,.72,.42])))
        out=out+gl*(1-out*.4)
    res=Image.fromarray((np.clip(out,0,1)*255).astype('uint8'))
    if only: return res,aa,V
    return res
def poly(shape,*ps,soft=1.2):
    m=np.zeros(shape,np.uint8)
    for p in ps: cv2.fillPoly(m,[np.array(p,np.int32)],255,cv2.LINE_AA)
    return cv2.GaussianBlur(m,(0,0),soft).astype(np.float32)/255

def runq(img,quads,words,L,keep=.45,refl=.1,cream=(1,.965,.88),occ=None,bulb=1.0,edge=.018,gain=1.0,blur=25,bulbgap=.45,ref=None,flat=False,only=False):
    """the same runway, on flat pieces that meet: quads = [(far left, far right, near right, near left, v far, v near), ...] in pixels"""
    im=np.asarray(img.convert('RGB'),np.float32)/255; H,W=im.shape[:2]; X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32)); U=np.full((H,W),-9,np.float32); V=np.full((H,W),-9,np.float32); A=np.zeros((H,W),np.float32)
    for a,b,c,d,v1,v0 in quads:
        M=cv2.getPerspectiveTransform(np.array([a,b,c,d],np.float32),np.array([[0,v1],[1,v1],[1,v0],[0,v0]],np.float32)); w=M[2,0]*X+M[2,1]*Y+M[2,2]; u=(M[0,0]*X+M[0,1]*Y+M[0,2])/w; v=(M[1,0]*X+M[1,1]*Y+M[1,2])/w
        m=np.zeros((H*2,W*2),np.uint8); cv2.fillPoly(m,[np.round(np.array([a,b,c,d],np.float32)*2).astype(np.int32)],255,cv2.LINE_AA); m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255; big=m>0
        U[big]=u[big]; V[big]=v[big]; A=np.maximum(A,m)
    aa=A if occ is None else A*(1-occ)
    T=cv2.GaussianBlur(tex(words,min(L,24)),(0,0),1.2); TH=T.shape[0]; s=cv2.remap(T,(U*999).astype(np.float32),(TH-1-V*1000).astype(np.float32),cv2.INTER_LINEAR,borderValue=0).astype(np.float32)/255
    lum=im@np.array([.3,.59,.11],np.float32); m=(aa>.02).astype(np.float32); g=cv2.GaussianBlur(lum*m,(0,0),blur)/np.maximum(cv2.GaussianBlur(m,(0,0),blur),1e-3); rf=ref or np.percentile(lum[m>0],80); lt=np.clip(g/rf,.35,1.3); det=np.clip(1+keep*(lum-g)/np.maximum(g,.12),.4,1.6); L_=(lt*det*gain)[...,None]
    e=np.clip((edge-np.minimum(U,1-U))/.004,0,1); s=np.maximum(s,e*.92)[...,None]; col=PINK*L_*1.08*(1-s)+np.array(cream,np.float32)*np.clip(L_,.3,1.12)*s
    col=col+refl*cv2.GaussianBlur(im,(0,0),30)*(1-s*.5); k=cv2.GaussianBlur(A,(0,0),9)*(1-A)*(1 if occ is None else 1-occ)
    out=im*(1-.6*k[...,None]); out=out*(1-aa[...,None])+np.clip(col,0,1.2)*aa[...,None]
    if bulb:
        gl=np.zeros_like(out)
        for a,b,c,d,v1,v0 in quads:
            M=cv2.getPerspectiveTransform(np.array([[0,v1],[1,v1],[1,v0],[0,v0]],np.float32),np.array([a,b,c,d],np.float32)); 
            for j in range(int((v1-v0)/bulbgap)+1):
                vv=v0+.1+j*bulbgap
                if vv>v1: break
                P=cv2.perspectiveTransform(np.array([[[-.012,vv],[1.012,vv]]],np.float32),M)[0]; w=np.hypot(*(P[1]-P[0])); r=max(.7,w*.011*bulb)
                for x,y in P:
                    if not(0<=x<W and 0<=y<H) or (occ is not None and occ[int(y),int(x)]>.5): continue
                    q=int(r*9)+2; xi,yi=int(x),int(y-r); a0,b0,c0,d0=max(0,xi-q),min(W,xi+q+1),max(0,yi-q),min(H,yi+q+1); yy,xx=np.mgrid[c0:d0,a0:b0]; D=np.hypot(xx-x,yy-(y-r)); gl[c0:d0,a0:b0]=np.maximum(gl[c0:d0,a0:b0],np.clip(r+.5-D,0,1)[...,None]*np.array([1,.97,.86])+(np.exp(-(D/(r*2.6))**2)*.55)[...,None]*np.array([1,.72,.42]))
        out=out+gl*(1-out*.4)
    res=Image.fromarray((np.clip(out,0,1)*255).astype('uint8')); return (res,aa,V) if only else res
