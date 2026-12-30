import sys; sys.argv=['x','n']
src=open('upt.py').read().split("t=time.time()")[0]; exec(src)
im=Image.open('clean.png').convert('RGB'); t=time.time(); big(im,2,.25).crop((0,240,2560,1680)).save('tf/arc_gray.png'); print(time.time()-t)
