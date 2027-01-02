/* Global Academy: topo e rodape unicos (os mesmos da home) nas paginas antigas da Wix. Gerado por build.py */
(function () {
  if (window.__gaTopo) return; window.__gaTopo = 1;
  var TOP = __TOP__;
  var FOOT = __FOOT__;
  function fora() { return !document.documentElement.classList.contains('ga-std'); }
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
    var t = document.getElementById('ga-topo'), f = document.getElementById('ga-rodape');
    if (fora()) { if (t) t.remove(); if (f) f.remove(); return; }
    var c = document.getElementById('SITE_CONTAINER'); if (!c || !document.body) return;
    fontes();
    if (!t) document.body.insertBefore(peca('ga-topo', TOP), document.body.firstChild);
    if (!f) c.insertAdjacentElement('afterend', peca('ga-rodape', FOOT));
  }
  montar(); document.addEventListener('DOMContentLoaded', montar); setInterval(montar, 300);
})();
