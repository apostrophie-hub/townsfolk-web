from sc import *
import sys
O='/home/user/townsfolk-site/work/nashville-fashion-week/img/'; os.makedirs(O,exist_ok=True)
def hall(words=(),L=40,W=1920,H=1200,hz=250,k=420,**kw):
    """a plain drawn hall for the church night: a dark floor and two rows of chairs, no real place"""
    Y,X=np.mgrid[0:H,0:W].astype(np.float32); g=np.zeros((H,W,3),np.float32); fl=np.clip((Y-hz)/(H-hz),0,1); base=np.array([.075,.035,.075]); g[:]=base
    glow=np.exp(-(((X-W/2)/(W*.33))**2+((Y-hz)/(H*.42))**2)); g+=glow[...,None]*np.array([.42,.06,.22]); g+=(Y>hz)[...,None]*(.02+.05*fl[...,None])*np.array([1.,.55,.8])
    im=(np.clip(g,0,1)*255).astype(np.uint8); cx=W/2; d0=k/(H-1-hz); hw=lambda y:.52*(y-hz)
    # chairs, far to near
    for i in range(26,-1,-1):
        d=d0+.45+i*.62; y=hz+k/d
        if y>H+260: continue
        s=(y-hz)
        for side in(-1,1):
            for c in range(4,-1,-1):
                x=cx+side*(hw(y)*1.16+s*(.30*c+.13)); w=s*.115; h=s*.30; t=np.exp(-i/9); col=(np.array([70,26,58])*(.55+.75*t)+np.array([60,10,34])*np.exp(-c*.9)).clip(0,255)
                p=lambda a,b:(int(x+a*w),int(y-b*h))
                cv2.line(im,p(-.85,0),p(-.85,.5),col.tolist(),max(1,int(s*.012)),cv2.LINE_AA); cv2.line(im,p(.85,0),p(.85,.5),col.tolist(),max(1,int(s*.012)),cv2.LINE_AA)
                cv2.fillConvexPoly(im,np.array([p(-1,.46),p(1,.46),p(1+.25*-side,.56),p(-1+.25*-side,.56)],np.int32),(col*1.35).clip(0,255).tolist(),cv2.LINE_AA)
                a,b=p(-.95,1.04),p(.95,.56); r=max(1,int(w*.28)); cv2.rectangle(im,(a[0],a[1]+r),(b[0],b[1]),col.tolist(),-1,cv2.LINE_AA); cv2.rectangle(im,(a[0]+r,a[1]),(b[0]-r,b[1]),col.tolist(),-1,cv2.LINE_AA); cv2.circle(im,(a[0]+r,a[1]+r),r,col.tolist(),-1,cv2.LINE_AA); cv2.circle(im,(b[0]-r,a[1]+r),r,col.tolist(),-1,cv2.LINE_AA)
    r=[(y,cx-hw(y),cx+hw(y)) for y in(hz+22,hz+200,H-1)]
    return run(Image.fromarray(im),r,hz,k,words,L,shade='night',refl=.0,gain=1.12,bulb=1.0,bulbgap=.5,**kw)
def sv(im,n,w=None,q=80,box=None):
    if box: im=im.crop(box)
    if w and im.width>w: im=im.resize((w,round(im.height*w/im.width)),1)
    im.convert('RGB').save(O+n+'.webp',quality=q,method=6); print(n,im.size,os.path.getsize(O+n+'.webp')//1024)
if __name__=='__main__':
    want=sys.argv[1:]
    if 'hero' in want: a=road(); a.save('tf/hero.png')
    if 'tue' in want: tower(STACK('TUESDAY',top=8.55,h=1.05,g=.13)).save('tf/tue.png')
    if 'sat' in want: tower(STACK('SAT',top=8.62,h=.86,g=.1)).save('tf/sat.png')
    if 'wed' in want: arcade([('WED',.14,2.7,.12)]).save('tf/wed.png')
    if 'fri' in want: wma([('FRI',4.4,6.9,.16)]).save('tf/fri.png')
    if 'pth' in want: parth([('2012',3.75,5.05,.1)]).save('tf/pth.png')
    if 'thu' in want: hall([('THU',.25,1.35,.1)]).save('tf/thu.png')
