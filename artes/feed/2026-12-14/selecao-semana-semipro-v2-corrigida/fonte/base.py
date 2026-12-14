from PIL import Image
import numpy as np
cuts={'02-ataque':(510,1662),'03-meio-campo':(486,1662),'04-defesa':(498,1662),'05-numeros-e-site':(506,1662)}
for n,(y0,y1) in cuts.items():
    a=np.asarray(Image.open(n+'.jpg').convert('RGB')).astype(float)
    out=a.copy()
    L=np.median(a[y0:y1,48:84],axis=1); R=np.median(a[y0:y1,1356:1392],axis=1)
    # smooth vertically
    from scipy.ndimage import uniform_filter1d
    L=uniform_filter1d(L,41,axis=0); R=uniform_filter1d(R,41,axis=0)
    xs=np.linspace(0,1,1395-45)[None,:,None]
    mid=L[:,None,:]*(1-xs)+R[:,None,:]*xs
    # blend edges vertically over 14px
    reg=out[y0:y1,45:1395]
    w=np.ones((y1-y0,1,1))
    for i in range(14):
        w[i]=i/14; w[-1-i]=i/14
    out[y0:y1,45:1395]=reg*(1-w)+mid*w
    # add subtle noise to avoid banding
    out[y0:y1,45:1395]+=np.random.normal(0,0.8,out[y0:y1,45:1395].shape)
    Image.fromarray(np.clip(out,0,255).astype('uint8')).save('base-'+n+'.png')
