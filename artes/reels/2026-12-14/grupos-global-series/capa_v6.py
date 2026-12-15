import sys; src,out=sys.argv[1:3]; sys.argv=['x','--lib']
import render_v6 as V, numpy as np
from PIL import Image
im=Image.open(src).convert('RGBA'); a=np.zeros((V.PH,V.PW,4),'uint8'); a[...,:3]=(8,4,20)
y=np.arange(V.PH)/V.PH; a[...,3]=(np.clip((y-.56)/.12,0,1)*225).astype('uint8')[:,None]; im.alpha_composite(Image.fromarray(a))
V.put(im,V.txt('OS GRUPOS DA','Black',100,V.WHITE),540,1330); V.put(im,V.txt('GLOBAL SERIES','Black',124,V.GOLD,(255,150,30),28),540,1460)
im.convert('RGB').resize((1080,1920),Image.LANCZOS).save(out,quality=94)
