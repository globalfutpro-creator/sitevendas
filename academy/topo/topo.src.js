/* Global Academy: topo e rodape unicos (os mesmos da home) nas paginas antigas da Wix. Gerado por build.py */
(function () {
  if (window.__gaTopo) return; window.__gaTopo = 1;
  var TOP = __TOP__;
  var FOOT = __FOOT__;
  function fora() { return !document.documentElement.classList.contains('ga-std'); }
  function tema() {
    if (document.getElementById('ga-std-tema')) return;
    var s = document.createElement('style'); s.id = 'ga-std-tema'; s.textContent = __TEMA__; document.head.appendChild(s);
  }
  function membro() { return /^\/(account|profile)\//.test(location.pathname); }
  function fontes() {
    if (document.getElementById('ga-fonts')) return;
    var l = document.createElement('link'); l.id = 'ga-fonts'; l.rel = 'stylesheet';
    l.href = 'https://fonts.googleapis.com/css2?family=Teko:wght@500;600;700&family=Barlow:wght@400;500;600;700&display=swap';
    document.head.appendChild(l);
  }
  function peca(id, html) {
    var e = document.createElement('div'); e.id = id;
    var r = e.attachShadow({ mode: 'open' }); r.innerHTML = html;
    r.addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-on="menu"]'); if (!b) return;
      var d = r.querySelector('.ga-drop'); if (d) d.hidden = !d.hidden;
    });
    return e;
  }
  function montar() {
    /* nas telas de aula e do aluno so entram topo, rodape e fundo: o conteudo da aula nao muda */
    var aula = /^\/(account|profile|challenge|group|program|participant|members-area)/.test(location.pathname);
    document.documentElement.classList.toggle('ga-tema', !fora() && !aula);
    var t = document.getElementById('ga-topo'), f = document.getElementById('ga-rodape');
    if (fora()) { if (t) t.remove(); if (f) f.remove(); return; }
    var c = document.getElementById('SITE_CONTAINER'); if (!c || !document.body) return;
    fontes(); tema();
    if (!t) document.body.insertBefore(peca('ga-topo', TOP), document.body.firstChild);
    document.getElementById('ga-topo').style.position = aula ? 'static' : '';
    var sr = document.getElementById('ga-topo').shadowRoot, sair = sr.querySelectorAll('.ga-sair');
    if (membro() && !sair.length) {
      [['.ga-menu', 'ga-ml ga-sair'], ['.ga-drop', 'ga-dl ga-sair']].forEach(function (x) {
        var n = sr.querySelector(x[0]); if (!n) return;
        var a = document.createElement('a'); a.href = '/?sair=1'; a.className = x[1]; a.textContent = 'Sair'; n.appendChild(a);
      });
    } else if (!membro()) sair.forEach(function (n) { n.remove(); });
    if (!f) c.insertAdjacentElement('afterend', peca('ga-rodape', FOOT));
  }
  montar(); document.addEventListener('DOMContentLoaded', montar); setInterval(montar, 300);
})();
