from comp import *
import os
def road(words=(),L=60,**k):
    im=Image.open('pl1920/Nashville_Skyline_at_Night_I-65.jpeg')
    r=[(640,905,1106),(650,868,1074),(662,838,1046),(680,806,1016),(700,776,992),(740,716,966),(800,643,947),(850,580,945),(900,517,953),(1000,392,990),(1100,275,1040),(1200,160,1095),(1279,75,1136)]
    return run(im,r,618,1100,words,L,shade='night',refl=.03,bulb=1.1,bulbgap=.55,**k)
# The Arcade at dusk. Photograph by Isaac777 (28 April 2010). tf/arc_gray.png is made by clean.py and up2.py: grain and trash cans out, the store name off the sign, twice as large.
HZ,VX=960,1290
def _g(): return np.asarray(Image.open('tf/arc_gray.png').convert('L'),np.float32)/255
def arcade_occ():
    """the café chairs stand in front of the runway: dark shapes on a light floor"""
    g=cv2.GaussianBlur(_g(),(0,0),1.6); lo=cv2.GaussianBlur(_g(),(0,0),26); H,W=g.shape; z=poly((H,W),[(1330,1030),(1420,1030),(1700,1120),(2100,1439),(1560,1439),(1500,1330),(1370,1290),(1335,1190)],soft=9)
    return np.clip((np.maximum(.30,lo*.62)-g)/.10,0,1)*z
def neon(im,txt,box,px=8):
    """our own sign: one word in pink tube light"""
    S=2; H,W=im.shape[:2]; x0,y0,x1,y1=box; f=ImageFont.truetype('fonts/Yellowtail-Regular.ttf',400); b=f.getbbox(txt); k=min((x1-x0)*.86/(b[2]-b[0]),(y1-y0)*.80/(b[3]-b[1])); f=ImageFont.truetype('fonts/Yellowtail-Regular.ttf',int(400*k*S)); b=f.getbbox(txt)
    m=Image.new('L',(W*S,H*S)); d=ImageDraw.Draw(m); cx,cy=(x0+x1)/2*S,(y0+y1)/2*S; d.text((cx-(b[0]+b[2])/2,cy-(b[1]+b[3])/2),txt,fill=255,font=f); m=np.asarray(m.rotate(4,center=(cx,cy),resample=Image.BICUBIC).resize((W,H),1),np.float32)/255
    core=cv2.erode(m,np.ones((3,3))); core=cv2.GaussianBlur(core,(0,0),1.2); P=np.array([1,.10,.46]); out=im*(1-m[...,None])+m[...,None]*np.array([1,.30,.62]); out=out*(1-(core**2)[...,None]*.85)+(core**2)[...,None]*np.array([1,.90,.95])*.85
    for r,w in((7,.55),(22,.55),(70,.5),(190,.35)): out=out+(cv2.GaussianBlur(m,(0,0),r)[...,None]*P*w)*(1-out*.5)
    return out
def arcade_plate():
    p='tf/arc_plate.png'
    if not os.path.exists(p):
        g=_g(); H,W=g.shape; Y,X=np.mgrid[0:H,0:W].astype(np.float32)
        g=g*(1-.80*poly((H,W),[(700,1040),(1042,1040),(1036,1110),(1000,1170),(700,1230)],soft=40))      # the floor by the shop front goes back into the dark
        T=np.array([0,.10,.28,.50,.74,.92,1]); C=np.array([[9,5,13],[24,11,20],[84,38,22],[176,98,36],[240,172,84],[255,224,160],[255,244,216]],np.float32)/255
        g2=np.clip(g,0,1)**1.10; im=np.stack([np.interp(g2,T,C[:,i]) for i in range(3)],-1).astype(np.float32)
        # evening behind the glass roof
        sky=poly((H,W),[(898,24),(1546,24),(1500,300),(1392,668),(1196,668),(1050,380)],soft=1.6); q=np.clip((Y-20)/640,0,1); S0=np.array([[34,26,92],[96,44,132],[226,86,110],[255,176,96]],np.float32)/255; sk=np.stack([np.interp(q,[0,.38,.76,1],S0[:,i]) for i in range(3)],-1); glass=np.clip((g-.42)/.40,0,1); im=im*(1-(sky*glass)[...,None])+sk*(.80+.35*g[...,None])*(sky*glass)[...,None]
        roof=sky*(1-glass); im=im*(1-.55*roof[...,None])
        # lamps along the shops
        for x,y,r,a in((1268,790,60,.55),(1290,930,150,.50),(700,620,130,.20),(1660,760,160,.16)): im=im+a*np.exp(-(((X-x)**2+(Y-y)**2)/(2*r*r)))[...,None]*np.array([1,.62,.26])*(1-im*.6)
        # the sign box: a clean dark face and a warm tube round it, then our word
        S=[(1500,272),(1892,270),(1896,502),(1500,508)]; bx=poly((H,W),S,soft=1.4)[...,None]; im=im*(1-bx)+bx*(np.array([.085,.030,.075])+.05*np.clip(1-(Y-270)/240,0,1)[...,None]*np.array([1,.4,.8]))
        tb=np.zeros((H,W),np.uint8); cv2.polylines(tb,[np.array([(1494,264),(1898,262),(1902,510),(1494,516)],np.int32)],True,255,9,cv2.LINE_AA); tb=cv2.GaussianBlur(tb,(0,0),1.2).astype(np.float32)/255; im=im*(1-tb[...,None])+tb[...,None]*np.array([1,.95,.80]); im=im+(cv2.GaussianBlur(tb,(0,0),16)*.55)[...,None]*np.array([1,.66,.30])*(1-im*.6)
        im=neon(im,'Tonight',(1486,262,1912,520))
        im=im*(1-.45*np.clip((np.hypot((X-1290)/1500,(Y-760)/1000)-.62)/.6,0,1))[...,None]
        im=im+np.random.default_rng(3).normal(0,.010,(H,W))[...,None]; Image.fromarray((np.clip(im,0,1)*255).astype('uint8')).save(p)
    return Image.open(p)
def arcade(words=(),L=30,only=False,**k):
    r=[(y,VX-1.45*(y-HZ),VX+.52*(y-HZ)) for y in(1012,1200,1439)]; occ=arcade_occ()
    res,aa,V=run(arcade_plate(),r,HZ,856,words,L,shade='night',refl=.10,gain=1.0,bulb=1.0,bulbgap=.5,occ=occ,only=True,**k)
    im=np.asarray(res,np.float32)/255; g=_g(); P=np.array([1,.07,.42],np.float32)       # the pink light on the floor and the chairs beside it
    gl=cv2.GaussianBlur(aa.astype(np.float32),(0,0),60)*.75+cv2.GaussianBlur(aa.astype(np.float32),(0,0),170)*.55; im=im+(gl*(1-aa)*(.14+.75*g))[...,None]*P*(1-im*.7)
    res=Image.fromarray((np.clip(im,0,1)*255).astype('uint8')); return (res,aa,V) if only else res
def wma(words=(),L=10,**k):
    im=Image.open('pl1920/War_Memorial_Auditorium_Nashville_2018.jpg'); q=[((985,1141),(1180,1144),(1495,1319),(1240,1345),L,L-3.0),((1240,1345),(1495,1319),(1940,1530),(1500,1610),L-3.0,L-7.2)]
    return runq(im,q,words,L,keep=.8,refl=.06,bulb=.9,**k)
def parth(words=(),L=6,**k):
    im=Image.open('tf/pth_plate.png').convert('RGB'); P=lambda *a:[((x-360)*2,(y-640)*2) for x,y in a]
    q=[(*P((907,1104),(1000,1104),(1022,1140),(886,1140)),L,L-.9),(*P((886,1140),(1022,1140),(1052,1217),(853,1217)),L-.9,L-2.4),(*P((853,1217),(1052,1217),(1086,1279),(818,1279)),L-2.4,L-3.6)]
    return runq(im,q,words,L,keep=.8,refl=.05,bulb=1.1,bulbgap=.4,**k)
def tower(words=(),L=8.9,**k):
    im=Image.open('tf/tower_plate.png').convert('RGB'); s=1.5
    P=lambda *a:[(x*s,y*s) for x,y in a]
    q=[(*P((547,420),(684,368),(674,460),(534,505)),8.9,8.1),(*P((534,505),(674,460),(653,863),(501,900)),8.1,4.9),(*P((501,900),(653,863),(641,1625),(474,1640)),4.9,0)]
    occ=poly((im.height,im.width),P((0,905),(395,1158),(836,1412),(836,1447),(395,1207),(0,990)),P((395,1030),(416,1030),(408,1375),(385,1378)),P((500,1700),(520,1655),(545,1628),(566,1650),(560,1690)),soft=1.5)
    return runq(im,q,words,L,keep=1.0,refl=.10,bulb=1.3,occ=occ,bulbgap=.4,edge=.03,**k)
STACK=lambda t,top=8.6,h=1.18,g=.17,m=.17:[(c,top-(i+1)*h-i*g,top-i*(h+g),m) for i,c in enumerate(t)]
if __name__=='__main__':
    road([('THE',.35,2.2)]).save('/tmp/c1.jpg',quality=90); arcade([('WHOLE',.25,2.6)]).save('/tmp/c2.jpg',quality=90); wma([('TOWN',3.55,6.6,.1)]).save('/tmp/c3.jpg',quality=90); parth([('WAS',4.6,5.2),('THE',3.8,4.5)]).save('/tmp/c4.jpg',quality=90); tower(STACK('RUNWAY')).save('/tmp/c5.jpg',quality=90)
