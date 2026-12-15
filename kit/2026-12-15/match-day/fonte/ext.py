import sys; sys.path.insert(0, '/home/claude/w/md')
from base import *
for k in ['cabuloso','valhalla','fuleiroos','varzelona']: LOGO[k] = load(A + k + '.png')
TROF_S = load(A + 'trophy_semi.webp')
SILV = (150, 228, 255, 255); SILV2 = (214, 244, 255, 255)
CAMP = {
 'semi': dict(nome='DIVISION SEMI-PRO', curto='SEMI-PRO', fase='LIGA CLASSIFICATÓRIA', cor=SILV, cor2=SILV2, trof=TROF_S,
              top=(240, 252, 255), bot=(120, 190, 230), borda=(150, 228, 255, 230)),
 'gs': dict(nome='GLOBAL SERIES', curto='GLOBAL SERIES', fase='FASE DE GRUPOS', cor=GOLD, cor2=GOLD2, trof=TROF,
            top=(255, 236, 170), bot=(230, 160, 40), borda=(244, 196, 78, 230)),
}
SEMI = [
 dict(h='22h10', a='CABULOSO ES', b='VALHALLA CLUB', la='cabuloso', lb='valhalla', fa='CABULOSO ES', fb='VALHALLA CLUB', camp='semi', tag='VITÓRIA CLASSIFICA O VALHALLA', grupo='LIGA'),
 dict(h='22h40', a='FULEIROOS ES', b='KV VARZELONA', la='fuleiroos', lb='varzelona', fa='FULEIROOS ES', fb='KV VARZELONA', camp='semi', tag='FULEIROOS: VENCER E TORCER', grupo='LIGA'),
]
for j in JOGOS: j['camp'] = 'gs'
TODOS = SEMI + JOGOS
