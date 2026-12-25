import sys; sys.argv=['x']; exec(open('pack.py').read().split("for n in ('A_dusk'")[0])
from PIL import ImageFilter
for n,cut in (('A',.16),('Ac',.13)):
    a=raw(n+'_ink'); v=np.concatenate([a[...,:3],a[...,3:]*1.2],-1); e=np.zeros(v.shape[:2],np.float32)
    for dy,dx in ((0,1),(1,0),(1,1),(1,-1)):
        d=np.linalg.norm(v-np.roll(v,(dy,dx),(0,1)),axis=-1); e=np.maximum(e,d)
    e[:2]=e[-2:]=0; e[:,:2]=e[:,-2:]=0; m=np.clip((e-cut)/.12,0,1); im=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.7)); im.convert('RGB').save('page/img/%s_ink.webp'%n,quality=88,method=6); print(n,im.size,m.mean())
