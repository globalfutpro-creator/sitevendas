# Telas da transmissão 15/12 (Lia) · 1920x1080 @2x · visual do Match Day 15/12 (pecas.py + CENA-1)
import asyncio,re,json,os,sys
sys.argv=[sys.argv[0]]+sys.argv[1:]
D='/home/claude/w/md/'
src=open('/home/claude/sitevendas/kit/2026-12-15/match-day/fonte/pecas.py').read().split('slug=lambda')[0].replace('from playwright.async_api import async_playwright','')
exec(src)
from playwright.async_api import async_playwright
W,H=1920,1080
L=dict(cabuloso='cabulosoes',valhalla='valhallaclub',fuleiroos='fuleirooses',varzelona='kvvarzelona',onze21='onze21',spartacus='spartacuses',nexus='nexussaf',morro='morroaltofc')
for j in J: j['la']=L[j['la']]; j['lb']=L[j['lb']]
key=lambda n:re.sub(r'[^a-z0-9]','',n.lower())
def tab(p,marc):
    t=re.sub(r'\s+',' ',open(f'/home/claude/w/site/{p}.txt').read()); t=t[t.index(marc):]; R=[]
    for m in re.finditer(r'\|(\d\d)\|([^|]+)(?:\|[▬▲▼])?\|(\d+)\|(\d+)\|(\d+)\|(\d+)\|(\d+)\|(\d+)\|(\d+)\|([+-]?\d+)(?=\|)',t):
        if R and int(m[1])!=len(R)+1: break
        R.append([m[1],m[2].strip()]+[m[i] for i in range(3,11)])
    return R
SEMI=tab('s22','Classificação de Liga classificatória'); GR={g:tab('s16',f'Classificação de Grupo {g}') for g in 'ABC'}
assert len(SEMI)==20 and all(len(v)==4 for v in GR.values()),(len(SEMI),GR)
ROW={key(r[1]):r for r in SEMI}; ROWG={key(r[1]):(g,r) for g,v in GR.items() for r in v}
PL=json.load(open('/home/claude/w/site/pl.json')); PK=['2769','2775','2926','2916']
def squad(k,side):
    v=[x for kk,x in PL.items() if kk.startswith(PK[k])]; return v[side]
POS={'GK':'GOL','CB':'ZAG','LB':'LE','RB':'LD','ALA':'ALA','CDM':'VOL','CM':'MC','CAM':'MEI','ST':'ATA','LW':'PE','RW':'PD','LM':'ALA','RM':'ALA',None:'·'}
ORD=['GOL','LE','LD','ZAG','ALA','VOL','MC','MEI','PE','PD','ATA','·']
T=lambda x,y,w,h,fs,s,ex='',cl='':f'<div class="abs ct {cl}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;font-size:{fs}px;white-space:nowrap;{ex}">{s}</div>'
def hd(tag='AO VIVO · CLUBS 11V11 · GLOBAL PRO E-SPORTS',live=True):
    c='live abs' if live else 'p2 abs'
    return f'''{topo(96,60,42)}<div class="{c}" style="left:595px;top:62px;width:730px;height:56px;font-size:22px;letter-spacing:.06em;gap:14px">{'<i class="dot" style="width:14px;height:14px"></i>' if live else ''}{tag}</div>{img('selo-fc27','right:64px;top:66px;height:46px','abs')}'''
ft=lambda s='GLOBALPROESPORTS.COM':T(0,1018,1920,34,19,s,'font-weight:800;letter-spacing:.22em;color:#d9c9ff')
CSS+='''.se{font-family:Se;font-style:italic;font-weight:500}.slot{position:absolute;border:3px dashed rgba(255,255,255,.0);background:linear-gradient(180deg,#fff,#d9d3f2);border-radius:18px}
table{border-collapse:separate;border-spacing:0;position:absolute}td,th{text-align:center;font-weight:700}th{color:#d9c9ff;font-weight:800;letter-spacing:.06em}td.n{text-align:left;font-family:An;font-weight:400}'''
def versus(j,y=200,z=190,fs=66,mid='<span class="gold">VS</span>',msz=120):
    return f'''{img(j['la'],f'left:150px;top:{y}px;width:{z}px;height:{z}px','abs')}{img(j['lb'],f'left:{1770-z}px;top:{y}px;width:{z}px;height:{z}px','abs')}
{T(360,y,430,z,fs,j['A'],cl='an')}{T(1130,y,430,z,fs,j['B'],cl='an')}{T(800,y,320,z,msz,mid,cl='an')}'''
S={}
# 01 começa já
def comeca():
    rows=''.join(f'''<div class="{j['c']}"><div class="pn" style="left:{60+i*456}px;top:800px;width:432px;height:180px;border-radius:24px"></div><div class="hr abs" style="left:{60+i*456+146}px;top:774px;width:140px;height:54px;font-size:38px">{j['h']}</div>{img(j['la'],f'left:{60+i*456+46}px;top:842px;width:116px;height:116px','abs')}{img(j['lb'],f'left:{60+i*456+270}px;top:842px;width:116px;height:116px','abs')}{T(60+i*456+162,842,108,116,44,'VS','color:var(--c)','an')}</div>''' for i,j in enumerate(J))
    return bg(W,H,770)+hd('TERÇA · 15/12 · LIVE ÀS 22H')+T(0,176,1920,60,44,'A bola vai rolar na Ulisses TV','color:#f5cb62','se')+T(0,236,1920,230,210,'COMEÇA JÁ','','an gold')+f'<div class="pn s" style="left:660px;top:500px;width:600px;height:210px;border-radius:28px;border-color:#f4b63e"></div>'+rows+ft()
S['01-COMECA-JA']=comeca
def voltamos(): 
    return bg(W,H,700,.4)+hd()+T(0,250,1920,60,48,'Não sai daí','color:#f5cb62','se')+T(0,320,1920,250,230,'VOLTAMOS JÁ','','an gold')+img('trophy_semi','left:700px;top:620px;width:240px;height:300px','abs')+img('trophy','left:980px;top:620px;width:240px;height:300px','abs')+T(0,940,1920,44,28,'DIVISION SEMI-PRO &nbsp;·&nbsp; GLOBAL SERIES','font-weight:800;letter-spacing:.12em')+ft()
S['10-VOLTAMOS-JA']=voltamos
def fim():
    return bg(W,H,690,-.5)+hd('OBRIGADO PELA COMPANHIA',False)+T(0,210,1920,60,48,'Fim de transmissão','color:#f5cb62','se')+T(0,280,1920,230,200,'ATÉ QUINTA','','an gold')+T(0,520,1920,50,32,'GLOBAL SERIES VOLTA NA QUINTA, 17/12, ÀS 23H10','font-weight:800;letter-spacing:.08em')+f'''<div class="pn s" style="left:260px;top:660px;width:680px;height:250px;border-radius:28px"></div>{img('mglobal','left:310px;top:715px;width:300px;height:140px','abs')}{T(620,690,290,190,30,'<div style="line-height:1.5;text-align:center">Siga<br><b>@globalproesports</b></div>','font-weight:600;font-size:26px')}
<div class="pn s" style="left:980px;top:660px;width:680px;height:250px;border-radius:28px"></div>{img('logo-ulisses-tv','left:1030px;top:690px;width:230px;height:190px','abs')}{T(1290,690,340,190,26,'<div style="line-height:1.5;text-align:center">Inscreva-se no canal<br><b>Ulisses TV</b></div>','font-weight:600')}'''+T(0,940,1920,40,24,'Narração: José Augusto · @narradorjose_augusto','font-weight:700;color:#d9c9ff')+ft()
S['14-ENCERRAMENTO']=fim
def insc():
    return bg(W,H,975,.2)+hd()+f'''{img('eternity','left:1230px;top:190px;width:560px;height:760px','abs')}<div class="se abs" style="left:130px;top:236px;font-size:50px;color:#f5cb62">Falta o seu escudo</div><div class="an gold abs" style="left:126px;top:310px;font-size:190px;line-height:1.1;white-space:nowrap">ETERNITY</div><div class="an gold abs" style="left:126px;top:510px;font-size:190px;line-height:1.1;white-space:nowrap">CUP #2</div><div class="abs" style="left:130px;top:742px;font-size:32px;font-weight:700;width:900px;line-height:1.4">Vagas limitadas. Garanta a sua pelo site.</div><div class="live abs" style="left:130px;top:830px;width:760px;height:92px;font-size:38px;letter-spacing:.04em">GLOBALPROESPORTS.COM</div>'''
S['12-INSCRICAO-ETERNITY-CUP']=insc
def patro():
    return bg(W,H,820,-.3)+hd()+T(0,200,1920,60,48,'Esta transmissão tem o apoio de','color:#f5cb62','se')+f'<div class="abs" style="left:360px;top:310px;width:1200px;height:560px;border-radius:36px;background:linear-gradient(180deg,#fff,#e9e4f8);border:5px solid #dfa53a"></div>'+T(0,910,1920,60,30,'QUER SUA MARCA AQUI? FALE COM A GLOBAL PRO','font-weight:800;letter-spacing:.08em')+ft()
S['13-PATROCINIO-TELA']=patro
# tabelas
def tsemi():
    def tb(rs,x):
        r=''.join(f'''<tr style="height:70px"><td style="width:62px;font-family:An;font-weight:400;font-size:30px;color:{'#1d0a35' if int(a[0])<=8 else '#d9c9ff'}"><span style="display:inline-block;width:48px;line-height:46px;border-radius:12px;{'background:linear-gradient(180deg,#efe9ff,#a48ff0)' if int(a[0])<=8 else 'border:1px solid #6d55a8'}">{int(a[0])}</span></td><td style="width:70px">{img(key(a[1]),'width:50px;height:50px;margin:auto')}</td><td class="n" style="width:366px;font-size:32px">{a[1].upper()}</td><td style="width:80px;font-family:An;font-weight:400;font-size:36px;color:#f5cb62">{a[2]}</td>{''.join(f'<td style="width:82px;font-size:25px">{v}</td>' for v in (a[3],a[4],a[9]))}</tr>''' for a in rs)
        return f'<table style="left:{x+22}px;top:296px"><tr style="height:44px;font-size:20px"><th></th><th></th><th></th><th>PTS</th><th>J</th><th>V</th><th>SG</th></tr>{r}</table>'
    return bg(W,H,900)+hd('DIVISION SEMI-PRO · LIGA CLASSIFICATÓRIA',False)+T(0,150,1920,110,88,'CLASSIFICAÇÃO','','an gold')+''.join(f'<div class="pn s" style="left:{x}px;top:280px;width:888px;height:640px;border-radius:26px"></div>' for x in (60,972))+tb(SEMI[:8],60)+tb(SEMI[8:16],972)+T(0,936,1920,40,23,'OS 8 PRIMEIROS VÃO AO MATA-MATA &nbsp;·&nbsp; TABELA ANTES DOS JOGOS DE 15/12','font-weight:800;letter-spacing:.06em;color:#c9b8ff')+ft()
S['09A-CLASSIFICACAO-SEMI-PRO']=tsemi
def tgs():
    o=''
    for i,g in enumerate('ABC'):
        x=60+i*606
        r=''.join(f'''<tr style="height:126px"><td style="width:88px">{img(key(a[1]),'width:74px;height:74px;margin:auto')}</td><td class="n" style="width:246px;font-size:29px;white-space:nowrap">{a[1].upper()}</td><td style="width:62px;font-family:An;font-weight:400;font-size:40px;color:#f5cb62">{a[2]}</td><td style="width:50px;font-size:24px">{a[3]}</td><td style="width:56px;font-size:24px">{a[9]}</td></tr>''' for a in GR[g])
        o+=f'<div class="g"><div class="pn" style="left:{x}px;top:300px;width:588px;height:620px;border-radius:26px"></div><div class="p1" style="left:{x+194}px;top:274px;width:200px;height:52px;font-size:26px;letter-spacing:.08em">GRUPO {g}</div><table style="left:{x+38}px;top:340px"><tr style="height:40px;font-size:19px"><th></th><th></th><th>PTS</th><th>J</th><th>SG</th></tr>{r}</table></div>'
    return bg(W,H,900,.3)+hd('GLOBAL SERIES · FASE DE GRUPOS',False)+T(0,150,1920,110,88,'CLASSIFICAÇÃO','','an gold')+o+T(0,936,1920,40,23,'TABELA ANTES DOS JOGOS DE 15/12','font-weight:800;letter-spacing:.06em;color:#f5cb62')+ft()
S['09B-CLASSIFICACAO-GLOBAL-SERIES']=tgs
def prox():
    s=re.sub(r'\s+',' ',open('/home/claude/w/site/s16.txt').read()); G=[]
    for g in 'ABC':
        b=s[s.index(f'Calendário da fase · Grupo {g}'):]; b=b[:3500]
        for m in re.finditer(r'17/12 · (\d\dh\d\d)\|Agendada\|([^|]+)\|VS\|([^|]+)\|',b):
            if (g,m[1],m[2],m[3]) not in G and len([q for q in G if q[0]==g])<2 and ROWG[key(m[2])][0]==g: G.append((g,m[1],m[2].strip(),m[3].strip()))
    G=[g for g in G if 'Global Esports' not in g]; print('PROX',G); o=f'<div class="g"><div class="pn" style="left:972px;top:738px;width:888px;height:186px;border-radius:26px"></div>{img("trophy","left:1010px;top:752px;width:110px;height:158px","abs")}{T(1140,760,690,80,50,"QUEM AVANÇA?",cl="an")}{T(1140,842,690,44,22,"COMENTE O SEU PALPITE NO CHAT","font-weight:800;letter-spacing:.06em;color:var(--c)")}</div>'
    for i,(g,h,a,b) in enumerate(G):
        x=60+(i%2)*912; y=310+(i//2)*214
        o+=f'''<div class="g"><div class="pn" style="left:{x}px;top:{y}px;width:888px;height:186px;border-radius:26px"></div>{img(key(a),f'left:{x+28}px;top:{y+35}px;width:116px;height:116px','abs')}{img(key(b),f'left:{x+744}px;top:{y+35}px;width:116px;height:116px','abs')}{T(x+150,y+35,210,116,30,a.upper(),cl='an')}{T(x+528,y+35,210,116,30,b.upper(),cl='an')}<div class="hr abs" style="left:{x+366}px;top:{y+40}px;width:156px;height:62px;font-size:44px">{h}</div>{T(x+344,y+112,200,34,20,'GRUPO '+g,'font-weight:800;letter-spacing:.08em;color:var(--c)')}</div>'''
    return bg(W,H,940,-.2)+hd('GLOBAL SERIES · FASE DE GRUPOS',False)+T(0,150,1920,120,96,'PRÓXIMOS JOGOS &nbsp;·&nbsp; QUINTA 17/12','','an gold')+o+ft()
S['11-PROXIMOS-JOGOS']=prox
slug=lambda j:(j['h']+'-'+j['A']+'-x-'+j['B']).replace(' ','-')
def escal(k):
    j=J[k]; o=''
    for s in (0,1):
        P=sorted([p for p in squad(k,s)],key=lambda p:-p['j']); gk=[p for p in P if p['pos']=='GK'][:1]; P=(gk+[p for p in P if p['pos']!='GK'])[:11]
        P.sort(key=lambda p:ORD.index(POS[p['pos']])); x=60+s*912
        o+=f'''<div class="pn" style="left:{x}px;top:270px;width:888px;height:660px;border-radius:26px"></div>{img(j['la' if s==0 else 'lb'],f'left:{x+36}px;top:290px;width:100px;height:100px','abs')}<div class="an abs" style="left:{x+162}px;top:302px;font-size:58px;line-height:76px">{j['A' if s==0 else 'B']}</div>'''
        for i,p in enumerate(P):
            c,r=divmod(i,6); xx=x+36+c*418; yy=416+r*82
            o+=f'''<div class="p1" style="left:{xx}px;top:{yy+13}px;width:80px;height:40px;font-size:20px;border-radius:12px">{POS[p['pos']].replace('·','JOG')}</div><div class="abs" style="left:{xx+98}px;top:{yy}px;width:300px;height:66px;line-height:66px;font-weight:800;font-size:29px;white-space:nowrap">{p['n']}</div>'''
    return bg(W,H,960,.1*k)+f'<div class="{j["c"]}">'+hd(j['sub'],False)+T(0,148,1920,100,80,'QUEM MAIS JOGOU' if k!=2 else 'OS ELENCOS','','an gold')+o+T(0,946,1920,40,22,'ATLETAS COM MAIS JOGOS NO SITE &nbsp;·&nbsp; A ESCALAÇÃO OFICIAL SAI NA HORA DO JOGO' if k!=2 else 'ATLETAS INSCRITOS NO SITE &nbsp;·&nbsp; A ESCALAÇÃO OFICIAL SAI NA HORA DO JOGO','font-weight:800;letter-spacing:.06em;color:var(--c)')+'</div>'+ft()
def interv(k):
    j=J[k]
    if j['c']=='s': a,b=ROW[key(j['A'])],ROW[key(j['B'])]; pre=''
    else: a,b=ROWG[key(j['A'])][1],ROWG[key(j['B'])][1]
    L=[('POSIÇÃO',int(a[0]),int(b[0]),1),('PONTOS',a[2],b[2],0),('JOGOS',a[3],b[3],2),('VITÓRIAS',a[4],b[4],0),('GOLS MARCADOS',a[7],b[7],0),('GOLS SOFRIDOS',a[8],b[8],1),('SALDO DE GOLS',a[9],b[9],0)]; o=''
    for i,(n,u,v,m) in enumerate(L):
        y=432+i*72; U,V=int(u),int(v); wa=(U<V if m==1 else U>V) and m!=2; wb=(V<U if m==1 else V>U) and m!=2
        q=lambda v:f'{v}º' if n=='POSIÇÃO' else v
        st=lambda w:'background:linear-gradient(180deg,var(--c1),var(--c2));color:#1d0a35' if w else 'border:2px solid var(--bd);color:#fff'
        if a[3]=='0' or b[3]=='0': wa=wb=False
        o+=T(360,y,240,58,38,q(u),f'border-radius:16px;{st(wa)}','an')+T(620,y,680,58,27,n,'font-weight:800;letter-spacing:.1em')+T(1320,y,240,58,38,q(v),f'border-radius:16px;{st(wb)}','an')
    bx=lambda x:f'<div class="slot" style="left:{x}px;top:216px;width:130px;height:150px"></div>'
    return bg(W,H,960,.15*k)+f'<div class="{j["c"]}">'+hd('INTERVALO · '+j['sub'],False)+f'<div class="pn" style="left:330px;top:404px;width:1260px;height:536px;border-radius:26px"></div>'+versus(j,200,180,58,'×',80)+bx(800)+bx(990)+o+T(0,952,1920,36,21,'CAMPANHA NO CAMPEONATO ANTES DESTE JOGO','font-weight:800;letter-spacing:.08em;color:var(--c)')+'</div>'+ft()
def placar(k):
    j=J[k]; bx=lambda x:f'<div class="slot" style="left:{x}px;top:310px;width:200px;height:240px;border-radius:26px"></div>'
    return bg(W,H,700,-.12*k)+f'<div class="{j["c"]}">'+hd(j['sub'],False)+T(0,150,1920,110,92,'FIM DE JOGO','','an gold')+img(j['la'],'left:180px;top:300px;width:270px;height:270px','abs')+img(j['lb'],'left:1470px;top:300px;width:270px;height:270px','abs')+bx(700)+bx(1020)+T(900,310,120,240,110,'×',cl='an')+T(60,590,510,90,64,j['A'],cl='an')+T(1350,590,510,90,64,j['B'],cl='an')+f'''<div class="pn" style="left:460px;top:730px;width:1000px;height:220px;border-radius:28px"></div><div class="p1" style="left:760px;top:702px;width:400px;height:56px;font-size:27px;letter-spacing:.08em">CRAQUE DO JOGO</div><div class="slot" style="left:510px;top:786px;width:900px;height:130px"></div></div>'''+ft()
DU=[('mottanav','maatheussan'),('yGuibran7','Casseb__'),('Tiogord0','z_Mind10'),('SantZera14','DollySacana')]
def duelo(k):
    j=J[k]; P=[next(p for p in squad(k,s) if p['n']==DU[k][s]) for s in (0,1)]; o=''
    R=[('JOGOS','j'),('NOTA MÉDIA','media'),('GOLS','g'),('ASSISTÊNCIAS','a'),('MELHOR EM CAMPO','mvp')]; f=lambda v:float(str(v).replace(',','.'))
    for i,(n,q) in enumerate(R):
        y=500+i*84; u,v=P[0][q],P[1][q]; st=lambda w:'background:linear-gradient(180deg,var(--c1),var(--c2));color:#1d0a35' if w else 'border:2px solid var(--bd);color:#fff'
        o+=T(560,y,200,66,42,u,f'border-radius:16px;{st(f(u)>f(v) and q!="j")}','an')+T(760,y,400,66,25,n,'font-weight:800;letter-spacing:.07em')+T(1160,y,200,66,42,v,f'border-radius:16px;{st(f(v)>f(u) and q!="j")}','an')
    for s in (0,1):
        x=60 if s==0 else 1400
        o+=f'<div class="pn" style="left:{x}px;top:290px;width:460px;height:640px;border-radius:28px"></div>'+img(j['la' if s==0 else 'lb'],f'left:{x+85}px;top:330px;width:290px;height:290px','abs')+T(x,650,460,90,min(64,int(760/len(P[s]['n']))),P[s]['n'],cl='an')+f'''<div class="p1" style="left:{x+130}px;top:760px;width:200px;height:50px;font-size:25px">{POS[P[s]['pos']]}</div>'''+T(x,830,460,50,26,j['A' if s==0 else 'B'],'font-weight:800;letter-spacing:.06em;color:var(--c)')
    return bg(W,H,960,-.2+.15*k)+f'<div class="{j["c"]}">'+hd(j['sub'],False)+T(0,150,1920,120,98,'DUELO DA NOITE','','an gold')+T(560,310,800,160,140,'<span class="gold">VS</span>',cl='an')+o+T(0,946,1920,40,21,'NÚMEROS DO CARD DE CADA ATLETA NO SITE, EM 15/12','font-weight:800;letter-spacing:.08em;color:var(--c)')+'</div>'+ft()
def enq(k):
    j=J[k]; o=''
    for s in (0,1):
        x=60 if s==0 else 990
        o+=f'''<div class="pn" style="left:{x}px;top:360px;width:870px;height:480px;border-radius:30px"></div>{img(j['la' if s==0 else 'lb'],f'left:{x+50}px;top:430px;width:260px;height:260px','abs')}{T(x+330,420,510,100,66,j['A' if s==0 else 'B'],cl='an')}<div class="p1" style="left:{x+410}px;top:540px;width:350px;height:60px;font-size:27px">COMENTE &nbsp;{s+1}&nbsp; NO CHAT</div><div class="slot" style="left:{x+410}px;top:630px;width:350px;height:130px"></div>'''
    return bg(W,H,985,.25-.15*k)+f'<div class="{j["c"]}">'+hd('ENQUETE AO VIVO · VOTE NO CHAT')+T(0,156,1920,130,112,'QUEM LEVA ESSA?','','an gold')+T(0,290,1920,44,30,j['sub']+' · '+j['h'],'font-weight:800;letter-spacing:.06em;color:var(--c)')+o+T(0,866,1920,60,40,'A torcida decide antes da bola rolar','','se')+'</div>'+ft()
AB=[('CAB','VAL'),('FUL','KVV'),('O21','SPA'),('NEX','MAF')]
def bug(k):
    j=J[k]; sl=lambda x:f'<div class="abs" style="left:{x}px;top:40px;width:84px;height:84px;background:linear-gradient(180deg,#fff,#d9d3f2)"></div>'
    return f'''<div class="{j['c']}"><div class="abs" style="left:40px;top:40px;width:700px;height:84px;border-radius:16px;background:linear-gradient(180deg,#34105c,#180730);border:3px solid var(--bd)"></div>{img(j['la'],'left:54px;top:50px;width:64px;height:64px','abs')}{img(j['lb'],'left:662px;top:50px;width:64px;height:64px','abs')}{T(128,40,170,84,50,AB[k][0],cl='an')}{T(482,40,170,84,50,AB[k][1],cl='an')}{sl(304)}{sl(392)}
<div class="abs" style="left:310px;top:124px;width:160px;height:50px;border-radius:0 0 14px 14px;background:linear-gradient(180deg,var(--c1),var(--c2))"></div><div class="p2" style="left:484px;top:130px;width:256px;height:38px;font-size:18px;letter-spacing:.06em">{NM[j['c']]}</div><div class="live abs" style="left:40px;top:130px;width:256px;height:38px;font-size:18px;letter-spacing:.08em">AO VIVO</div></div>'''
def selo(): return f'''<div class="abs" style="left:40px;top:640px;width:420px;height:210px;border-radius:22px;background:linear-gradient(180deg,#34105c,#180730);border:3px solid #dfa53a"></div>{T(40,648,420,48,22,'OFERECIMENTO','font-weight:800;letter-spacing:.16em;color:#f5cb62')}<div class="abs" style="left:60px;top:700px;width:380px;height:130px;border-radius:14px;background:#fff"></div>'''
TRANSP={}
for k,j in enumerate(J):
    q=slug(j)
    S[f'04-ELENCOS-{q}']=lambda k=k:escal(k); S[f'06-INTERVALO-{q}']=lambda k=k:interv(k); S[f'07-PLACAR-FINAL-{q}']=lambda k=k:placar(k)
    S[f'15-NOVA-DUELO-{q}']=lambda k=k:duelo(k); S[f'16-NOVA-ENQUETE-{q}']=lambda k=k:enq(k); TRANSP[f'05-PLACAR-FIXO-{q}']=lambda k=k:bug(k)
TRANSP['13-PATROCINIO-SELO']=selo
# camadas para o Vini
for n,t,s in (('ABERTURA','A NOITE COMEÇA','Global Pro × Ulisses TV'),('GOL','GOOOL','Clubs 11v11'),('REPLAY','REPLAY','De novo, com calma')):
    TRANSP[f'vini-{n}-lettering']=lambda t=t,s=s:T(0,380,1920,70,60,s,'color:#f5cb62','se')+T(0,450,1920,300,280 if len(t)<8 else 220,t,'','an gold')
S['vini-FUNDO']=lambda:bg(W,H,770)
TRANSP['vini-TOPO']=lambda:topo(96,60,42)+img('selo-fc27','right:64px;top:66px;height:46px','abs')
TRANSP['vini-TROFEUS']=lambda:img('trophy_semi','left:660px;top:780px;width:260px;height:270px','abs')+img('trophy','left:1000px;top:780px;width:260px;height:270px','abs')
async def main():
    from PIL import Image
    f=sys.argv[1] if len(sys.argv)>1 else ''
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport=dict(width=W,height=H),device_scale_factor=2)
        for dic,tr in ((S,0),(TRANSP,1)):
            for n,fn in dic.items():
                if f and f not in n: continue
                css=CSS.replace('background:#1a0730','background:transparent') if tr else CSS
                open(D+'t.html','w').write(f'<meta charset=utf8><style>{css}</style><body style="width:{W}px;height:{H}px">{fn()}'); await pg.goto('file://'+D+'t.html'); await pg.evaluate('document.fonts.ready')
                bad=await pg.evaluate('[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src)'); 
                over=await pg.evaluate('[...document.querySelectorAll(".ct")].filter(e=>e.scrollWidth>e.clientWidth+2).map(e=>e.textContent.slice(0,40))')
                if bad or over: print('!!',n,bad,over)
                o=f'{D}out/{n}-3840x2160.png'; await pg.screenshot(path=o,omit_background=bool(tr))
                if not n.startswith('vini'):
                    im=Image.open(o); im.resize((W,H),Image.LANCZOS).save(f'{D}out/{n}-1920x1080.png')
        print('ok')
asyncio.run(main())
