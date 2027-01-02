"""Gera ga-topo.js (topo e rodape unicos) a partir do topo da home em ../ga-app.js. Rodar sempre que o topo da home mudar."""
import json,re,pathlib
D=pathlib.Path(__file__).parent
s=(D.parent/'ga-app.js').read_text(encoding='utf8')
i=s.find('var VIEWS = ')+12
v,_=json.JSONDecoder().raw_decode(s[i:])
h=v['eventos']
css=h[h.find('<style>')+7:h.find('</style>')]
a=h.find('<div class="ga-top">');b=h.find('<div class="ga-top-sp"')
top=h[a:b];foot=h[h.find('<footer'):h.find('</footer>')+9]
css+='\n.ga-top{position:static !important;width:100% !important}'
js=(D/'topo.src.js').read_text(encoding='utf8')
js=js.replace('__TOP__',json.dumps('<style>'+css+'</style><div style="font-family:Barlow,system-ui,sans-serif">'+top+'</div>')).replace('__FOOT__',json.dumps('<style>'+css+'</style><div style="font-family:Barlow,system-ui,sans-serif">'+foot+'</div>'))
js=js.replace('__TEMA__',json.dumps((D/'tema.css').read_text(encoding='utf8')))
(D/'ga-topo.js').write_text(js,encoding='utf8');print(len(js))
