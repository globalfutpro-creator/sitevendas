# camadas 4K transparentes das vinhetas (o Vini anima)
import vinheta as v, vinheta_semi as vs
from base import fundo, JOGOS; from ext import SEMI
for tag,m,js in (('SEMIPRO',vs,SEMI),('SERIES',v,JOGOS)):
    for n,j in enumerate(js,1):
        A,(L,R),C,B=m.layers(j); p=f"vin/{tag}-{n}-{j['h']}"
        for k,im in (('1-cabecalho',A),('2-escudo-esq',L),('3-escudo-dir',R),('4-centro-taca-hora',C),('5-site',B)): im.save(f'{p}-{k}.png')
        f=fundo(3840,2160,t=0.2)
        for im in (A,L,R,C,B): f.alpha_composite(im)
        f.convert('RGB').save(f'{p}-REFERENCIA.jpg',quality=92)
fundo(3840,2160,t=0.2).convert('RGB').save('vin/fundo-4K.jpg',quality=94)
