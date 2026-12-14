import sys; sys.path.insert(0, '/tmp/claude-0/-home-claude/614b75e3-2324-54cc-9f37-2363c8a9e711/scratchpad/md')
from base import *
for k in ['blk', 'cabuloso', 'vibe', 'armenio']: LOGO[k] = load(A + k + '.png')
TROF_S = load(A + 'trophy_semi.webp')
SILV = (150, 228, 255, 255); SILV2 = (214, 244, 255, 255)
CAMP = {
 'semi': dict(nome='DIVISION SEMI-PRO', curto='SEMI-PRO', fase='LIGA CLASSIFICATÓRIA', cor=SILV, cor2=SILV2, trof=TROF_S,
              top=(240, 252, 255), bot=(120, 190, 230), borda=(150, 228, 255, 230)),
 'gs': dict(nome='GLOBAL SERIES', curto='GLOBAL SERIES', fase='FASE DE GRUPOS', cor=GOLD, cor2=GOLD2, trof=TROF,
            top=(255, 236, 170), bot=(230, 160, 40), borda=(244, 196, 78, 230)),
}
SEMI = [
 dict(h='22h10', a='BLK ESPORTS', b='CABULOSO ES', la='blk', lb='cabuloso', fa='BLK ESPORTS', fb='CABULOSO ES',
      camp='semi', tag='BRIGA PELO MATA-MATA', grupo='LIGA'),
 dict(h='22h40', a='VIBE ESPORTS', b='CLUBE ARMENIO', la='vibe', lb='armenio', fa='VIBE ESPORTS', fb='CLUBE ARMENIO',
      camp='semi', tag='LÍDER EM CAMPO', grupo='LIGA'),
]
for j in JOGOS: j['camp'] = 'gs'
TODOS = SEMI + JOGOS
