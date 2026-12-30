"""Prepares the pictures for the 2015 website of Dr. Ruth. Input: S, the photos of him from the original site (kept outside this repository).
Only photos of Dr. Ruth and of the place where he was photographed are used. The stock pictures on the original belong to other people, so they stay out."""
from PIL import Image,ImageOps
S='/tmp/tumblr/img/'; I='/home/claude/site/work/terrance-ruth/img/'
wall=Image.open(S+'tumblr_static_8hitoojew7ockgcsosw0k4g0w.jpg').convert('RGB')   # 3735 x 6016
me=Image.open(S+'tumblr_static_clechbz5ctw8wkgc80ssckgow.jpg').convert('RGB')      # 418 x 418
amp=Image.open(I+'amphitheater.webp').convert('RGB')
def save(im,name,w,q=78): im.resize((w,round(im.height*w/im.width)),Image.LANCZOS).save(I+name+'.webp',quality=q,method=6); print(name,w,round(im.height*w/im.width))
save(wall.crop((0,900,3735,5480)),'wall',2400,70)          # wide screens: the camera moves down this picture
save(wall.crop((0,900,3735,5480)),'wall-m',1500,72)
save(wall.crop((1010,1300,3110,5480)),'wall-s',1000,72)    # phones
g=ImageOps.grayscale
save(g(wall.crop((60,820,1860,2070))),'first-windows',900)
save(g(wall.crop((1900,760,3735,2034))),'first-curve',900)
save(g(amp.crop((250,520,800,902))),'first-steps',720)   # the steps, without the person: a crop must not cut off his head
save(g(wall.crop((0,2900,1440,3900))),'first-stone',900)
save(g(wall.crop((1880,4480,2380,4960))),'first-socks',700)
save(me,'first-portrait',418,84)
save(wall.crop((900,2500,3000,5480)),'first-banner',640)
