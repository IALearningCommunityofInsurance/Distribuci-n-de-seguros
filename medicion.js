/* Insur·Insights · Medición con consentimiento previo (Google Analytics 4)
   Analytics solo se carga si el visitante acepta. Elección guardada 6 meses. */
(function () {
  var ID = 'G-ZFZTQSYZ6H', KEY = 'ii-consent', MAX = 1000 * 60 * 60 * 24 * 182;
  var active = false;
  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { if (active) window.dataLayer.push(arguments); };

  function read() {
    try {
      var v = JSON.parse(localStorage.getItem(KEY));
      return v && Date.now() - v.t < MAX ? v.ok : null;
    } catch (e) { return null; }
  }
  function save(ok) {
    try { localStorage.setItem(KEY, JSON.stringify({ ok: ok, t: Date.now() })); } catch (e) {}
  }
  function load() {
    if (active) return;
    active = true;
    window['ga-disable-' + ID] = false;
    gtag('js', new Date());
    gtag('config', ID);
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + ID;
    document.head.appendChild(s);
  }
  function unload() {
    active = false;
    window['ga-disable-' + ID] = true;
    var host = location.hostname.split('.');
    document.cookie.split(';').forEach(function (c) {
      var n = c.split('=')[0].trim();
      if (!/^_ga/.test(n)) return;
      var gone = n + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/';
      document.cookie = gone;
      for (var i = 0; i < host.length - 1; i++) document.cookie = gone + '; domain=.' + host.slice(i).join('.');
    });
  }

  if (read() === true) load();

  function ui() {
    var css = document.createElement('style');
    css.textContent =
      '#ii-cookies{position:fixed;left:16px;right:16px;bottom:16px;z-index:2147483000;max-width:720px;margin:0 auto;background:#002855;color:#fff;border-top:4px solid #e5352a;border-radius:8px;box-shadow:0 10px 30px rgba(0,0,0,.35);padding:18px 20px;font:400 15px/1.5 Krub,Arial,sans-serif;text-align:left}' +
      '#ii-cookies p{margin:0 0 12px;color:#fff;font:inherit}#ii-cookies a{color:#ff977e;text-decoration:underline}' +
      '#ii-cookies .ii-b{display:flex;gap:10px;flex-wrap:wrap}' +
      '#ii-cookies button{flex:1 1 140px;cursor:pointer;border:2px solid #fff;border-radius:5px;background:#fff;color:#002855;font:600 15px Krub,Arial,sans-serif;padding:9px 16px}' +
      '#ii-cookies-open{position:fixed;left:10px;bottom:10px;z-index:2147482999;cursor:pointer;background:#002855;color:#fff;border:1px solid rgba(255,255,255,.5);border-radius:20px;font:500 12px Krub,Arial,sans-serif;padding:5px 12px}' +
      '@media (max-width:820px){body:has(.iinav-dock) #ii-cookies-open{bottom:calc(84px + env(safe-area-inset-bottom))}}' +
      '@media print{#ii-cookies,#ii-cookies-open{display:none!important}}';
    document.head.appendChild(css);

    var open = document.createElement('button');
    open.id = 'ii-cookies-open';
    open.type = 'button';
    open.textContent = 'Cookies';
    open.onclick = show;

    function show() {
      open.remove();
      if (document.getElementById('ii-cookies')) return;
      var box = document.createElement('div');
      box.id = 'ii-cookies';
      box.setAttribute('role', 'dialog');
      box.setAttribute('aria-label', 'Aviso de cookies');
      box.innerHTML =
        '<p>Usamos cookies de Google Analytics para medir qué contenidos se leen. Solo se activan si las acepta. ' +
        '<a href="https://communityofinsurance.com/politica-de-privacidad/" target="_blank" rel="noopener">Política de privacidad</a></p>' +
        '<div class="ii-b"><button type="button" data-ok="1">Aceptar</button><button type="button" data-ok="0">Rechazar</button></div>';
      box.addEventListener('click', function (e) {
        var v = e.target.getAttribute && e.target.getAttribute('data-ok');
        if (v === null || v === undefined) return;
        save(v === '1');
        if (v === '1') load(); else unload();
        box.remove();
        document.body.appendChild(open);
      });
      document.body.appendChild(box);
    }

    if (read() === null) show(); else document.body.appendChild(open);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', ui); else ui();
})();
