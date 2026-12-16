from render import *
need(6,28,31); m=dict(M1,bg=((62,18,110),(16,8,44)),c2=VIO,c=GOLD); fr=bg(1.,m); band(fr,src(6,29.5,556,0,814,760),m); topo(fr)
put(fr,txt('DUAS VIRADAS','a',176,ital=.12,maxw=960),540,262); put(fr,txt('NA MESMA NOITE','a',66,GOLD,ital=.12),540,396)
for mm,x in ((M1,290),(M2,790)):
    put(fr,panel(460,290,30,(12,8,34),225,mm['c']),x,1640); put(fr,img(mm['l'][0]+'.png',h=205,w=220),x-112,1640); put(fr,img(mm['r'][0]+'.png',h=150,w=170),x+128,1640); put(fr,txt('×','800',48,mm['c'],sh=0),x+20,1640)
Image.fromarray(fr).save(A+'../capa-duas-viradas-2160x3840.jpg',quality=92); Image.fromarray(fr).resize((1080,1920),3).save(A+'../capa-duas-viradas-1080x1920.jpg',quality=93)
