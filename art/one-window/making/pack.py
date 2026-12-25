import sys,os; sys.path.insert(0,'.'); import bpy, numpy as np; from PIL import Image
def raw(n): i=bpy.data.images.load(os.path.abspath('lay/%s.exr'%n)); w,h=i.size; return np.array(i.pixels[:],dtype=np.float32).reshape(h,w,4)[::-1]
os.makedirs('page/img',exist_ok=True)
def put(n,a,q=90,al=None):
    a=np.clip(np.sqrt(np.clip(a,0,1)),0,1)*255; a+=np.random.default_rng(1).uniform(-.5,.5,a.shape); a=np.clip(a+.5,0,255).astype('uint8'); im=Image.fromarray(a)
    if al is not None: im.putalpha(Image.fromarray((np.clip(al,0,1)*255).astype('uint8')))
    im.save('page/img/%s.webp'%n,quality=q,method=6,exact=True); print(n,im.size,os.path.getsize('page/img/%s.webp'%n)//1024)
def un(d): return d[...,:3]/np.maximum(d[...,3:],.02)
for n in ('A_dusk','Ac_dusk','B_dusk'): d=raw(n); put(n,un(d),90,d[...,3])
for n in ('A_lamp','Ac_lamp','B_lamp'): put(n,raw(n)[...,:3]/4)
for n in ('A_heart','Ac_heart'): put(n,raw(n)[...,:3]/2,85)
put('sky',raw('A_sky')[...,:3],92); put('Aw',(raw('Aw_lamp')[...,:3]+raw('Aw_dusk')[...,:3])/4,90)
k=raw('Ac_crack'); a=np.zeros(k.shape[:2]+(3,)); a[...,0]=np.clip(k[...,0],0,1); a[...,1]=np.clip(k[...,1]/1.4,0,1); Image.fromarray((a*255).astype('uint8')).save('page/img/Ac_crack.webp',lossless=True)
