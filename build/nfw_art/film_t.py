"""Townsfolk home film: one pink runway unrolls through five real places. Each place holds one word of the sentence.
python3 film_t.py prep | frame T out.jpg | run i n"""
from sc import *
import sys,subprocess
from scipy.ndimage import distance_transform_edt as edt
FW,FH,FPS=1920,1080,30; D='/tmp/nfwf/'; os.makedirs(D,exist_ok=True)
E3=lambda x:1-(1-min(max(x,0),1))**3; IO=lambda x:(lambda x:x*x*(3-2*x))(min(max(x,0),1)); lerp=lambda a,b,t:a+(b-a)*t
# scene: function, words, L, camera (cx,cy,w) start and end, start time, length, roll direction
SC=[('road',road,[('THE',.35,2.5)],60,(960,760,1840),(925,735,1660),0.0,2.9),
('arcade',arcade,[('WHOLE',.14,2.8,.09)],30,(1290,740,2440),(1262,806,1980),2.9,2.45),
('wma',wma,[('TOWN',4.45,6.85,.1)],10,(1180,1010,1500),(1262,1124,1310),5.35,2.45),
('parth',parth,[('WAS',4.72,5.35,.16),('THE',3.78,4.52,.16)],6,(1200,640,2270),(1200,800,1640),7.8,2.45),
('tower',tower,STACK('RUNWAY',h=.68,g=.13,m=.23),8.9,(960,1700,1500),(960,990,1920),10.25,3.35),
('title',road,[],60,(960,585,1920),(960,585,1920),13.6,3.4)]
T1=17.0; TR=.42
def prep(k):
    n,f,w,L,*_=SC[k]; full,aa,V=f(words=w,L=L,only=True); bare=f(words=(),L=L,only=False,bulb=0) if 0 else None
    if n=='arcade': aa,V=run(arcade_plate(),[(y,VX-1.45*(y-HZ),VX+.52*(y-HZ)) for y in(1012,1200,1439)],HZ,856,w,L,bulb=0,only=True)[1:]      # the roll goes past the chairs
    base={'road':lambda:Image.open('pl1920/Nashville_Skyline_at_Night_I-65.jpeg'),'title':lambda:Image.open('pl1920/Nashville_Skyline_at_Night_I-65.jpeg'),'arcade':arcade_plate,'wma':lambda:Image.open('pl1920/War_Memorial_Auditorium_Nashville_2018.jpg'),'parth':lambda:Image.open('tf/pth_plate.png'),'tower':lambda:Image.open('tf/tower_plate.png')}[n]()
    ok=aa>.35; V=np.where(ok,V,0); i=edt(~ok,return_distances=False,return_indices=True); V=V[i[0],i[1]].astype(np.float32)
    vs=np.sort(V[ok]); q=vs[np.linspace(0,len(vs)-1,400).astype(int)]
    # edges of the runway at each distance, for the roll
    U=np.linspace(0,L,900); P=[]
    for v in q:
        yy,xx=np.where(ok&(np.abs(V-v)<max(.004,abs(v)*.004)))
        if len(xx)<2: P.append(P[-1] if P else (0,0,0,0)); continue
        a,b=xx.argmin(),xx.argmax(); P.append((xx[a],yy[a],xx[b],yy[b]))
    np.savez(D+n+'.npz',base=np.asarray(base.convert('RGB')),full=np.asarray(full),V=V,q=q,P=np.array(P,np.float32)); print(n,full.size,flush=True)
C={}
def load(n):
    if n not in C: C.clear(); z=np.load(D+n+'.npz'); C[n]={k:z[k] for k in z.files}
    return C[n]
def cam(c,H):
    cx,cy,w=c; s=FW/w; return np.array([[s,0,FW/2-cx*s],[0,s,FH/2-cy*s]],np.float32),s
def scene(k,t):
    """t = seconds since the scene began"""
    n,f,w,L,c0,c1,t0,ln=SC[k]; z=load(n); p=t/ln; tl=n=='title'
    c=[lerp(a,b,(IO(p*.9+.05) if n=='tower' else p*.75+.25*E3(p))) for a,b in zip(c0,c1)]
    if tl: c=[960-6*(1-p),585,1920*(1-.012*(1-E3(p)))]
    e=max(0,(t-(ln-TR))/TR)
    if e and not tl: c[2]*=1-.16*e*e
    M,s=cam(c,0); W=lambda a,fl=cv2.INTER_LINEAR:cv2.warpAffine(a,M,(FW,FH),flags=fl,borderMode=cv2.BORDER_REPLICATE)
    b=W(z['base']).astype(np.float32); 
    dur={'road':1.75,'arcade':1.35,'wma':1.45,'parth':1.35,'tower':2.35,'title':.9}[n]; d0=.35 if n=='road' else .12
    r=min(max((t-d0)/dur,0),1); g=1-(1-r)**(1.9 if n!='tower' else 1.25)
    if g<=0: out=b
    else:
        fu=W(z['full']).astype(np.float32); V=W(z['V']); i=g*399; j=int(min(i,398)); v=lerp(z['q'][j],z['q'][j+1],i-j); 
        if g>=1: a=np.ones_like(V)
        else: a=(V<=v).astype(np.float32); a=cv2.GaussianBlur(a,(0,0),.8)
        out=b+(fu-b)*a[...,None]
        if g<1:
            q=lerp(z['P'][j],z['P'][j+1],i-j); A=M[:,:2]@q[:2]+M[:,2]; B=M[:,:2]@q[2:]+M[:,2]; wd=np.hypot(*(B-A)); h=wd*(.12 if n!='tower' else .10)*(1-.55*g)
            up=np.array([0,-1.]) if n!='tower' else np.array([(B-A)[1],-(B-A)[0]])/max(wd,1); ex=(B-A)/max(wd,1)*wd*.012; A=A-ex; B=B+ex; lay=np.zeros((FH,FW,3),np.float32); m=np.zeros((FH,FW),np.uint8); N=22
            cv2.fillConvexPoly(m,np.round(np.array([A,B,B+up*h,A+up*h])*16).astype(np.int32),255,cv2.LINE_AA,4)
            for q_ in range(N):
                a0,a1=q_/N,(q_+1.3)/N; sh=np.sin(np.pi*(a0*.86+.07)); lt=.30+.85*sh**1.2+(.35 if .60<a0<.72 else 0); cv2.fillConvexPoly(lay,np.round(np.array([A+up*h*a0,B+up*h*a0,B+up*h*a1,A+up*h*a1])*16).astype(np.int32),(PINK*255*lt).clip(0,255).tolist(),cv2.LINE_8,4)
            m_=(m/255.)[...,None]; sd=cv2.GaussianBlur(m,(0,0),max(2,h*.35)).astype(np.float32)[...,None]/255; out=out*(1-.45*sd*(1-m_)); out=out*(1-m_)+lay*m_
    if tl: out=title(out,t)
    return out
_t={}
def title(im,t):
    if 'm' not in _t:
        f=ImageFont.truetype(F,196); s='THE WHOLE TOWN WAS THE RUNWAY.'; bb=f.getbbox(s); k=1776/(bb[2]-bb[0]); f=ImageFont.truetype(F,int(196*k)); bb=f.getbbox(s); m=Image.new('L',(FW,FH)); d=ImageDraw.Draw(m); x=(FW-(bb[2]-bb[0]))//2-bb[0]; y=74-bb[1]; pos=[]; cx=x
        for wd in s.split(' '): pos.append((cx,wd)); cx+=f.getlength(wd+' ')
        _t.update(m=1,f=f,y=y,pos=pos,h=bb[3]-bb[1]); print('title h',_t['h'],f.size)
    out=im
    top=np.linspace(1,0,FH)[:,None,None]**3; out=out*(1-.55*top)
    for i,(x,wd) in enumerate(_t['pos']):
        p=E3((t-.35-i*.12)/.5)
        if p<=0: continue
        m=Image.new('L',(FW,FH)); ImageDraw.Draw(m).text((x,_t['y']+(1-p)*_t['h']*1.05),wd,fill=255,font=_t['f']); m=np.asarray(m,np.float32)[...,None]/255; m[int(74+_t['h']+8):]=0; out=out*(1-m)+np.array([255,247,226],np.float32)*m
    return out
def sheet(im,y0,y1):
    """the runway itself passes over the lens. y0 top edge, y1 bottom edge, in frame heights"""
    a,b=int(y0*FH),int(y1*FH); A,B=max(a,0),min(b,FH)
    if B<=A: return im
    col=np.ones((B-A,FW,3),np.float32)*(PINK*255*1.06); im=im.copy(); im[A:B]=col
    for e in(70,FW-94): im[A:B,e:e+24]=(255,246,226)
    r=170
    for y in range(max(0,a-r),min(FH,a)):
        q=(a-y)/r; s=np.sin(np.pi*(q*.86+.07)); im[y]=np.clip(PINK*255*(.3+.85*s**1.2+(.3 if .6<q<.7 else 0)),0,255)
    for y in range(max(0,a-r-90),min(FH,max(0,a-r))): im[y]*=1-.4*(1-(a-r-y)/90)
    for y in range(B,min(FH,B+60)): im[y]*=1-.35*(1-(y-B)/60)
    return im
def frame(t):
    k=max(i for i,s in enumerate(SC) if t>=s[6]-1e-6); s=SC[k]; u=t-s[6]; im=scene(k,u)
    if k<len(SC)-1 and u>s[7]-TR: p=(u-(s[7]-TR))/TR; q=p*p*(1.6-.6*p); im=sheet(im,1.18-1.2*q,2)            # rises from the bottom
    if k>0 and u<TR: p=1-(1-u/TR)**2; im=sheet(im,-1,1.0-1.03*p)        # leaves at the top
    return np.clip(im,0,255).astype(np.uint8)
if __name__=='__main__':
    c=sys.argv[1]
    if c=='prep': [prep(int(k)) for k in sys.argv[2:]]
    if c=='frame':
        for t in sys.argv[2:]: Image.fromarray(frame(float(t))).save(f'/tmp/fr_{t}.jpg',quality=88)
    if c=='run':
        i,n=int(sys.argv[2]),int(sys.argv[3]); N=round(T1*FPS)
        for k in range(N*i//n,N*(i+1)//n): Image.fromarray(frame(k/FPS)).save(f'tf/fr/f{k:05d}.jpg',quality=94,subsampling=0)
        print('done',i)
    if c=='rng':
        for k in range(int(sys.argv[2]),int(sys.argv[3])): Image.fromarray(frame(k/FPS)).save(f'tf/fr/f{k:05d}.jpg',quality=94,subsampling=0)
