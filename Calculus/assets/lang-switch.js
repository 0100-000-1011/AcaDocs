(function () {
  var SCRIPT = (document.currentScript && document.currentScript.src) || (function () {
    var s = document.querySelector('script[src$="lang-switch.js"]'); return s ? s.src : "";
  })();
  var MN = '中文';
  // Under instant navigation the page URL changes without re-running scripts, so the
  // original script[src] may stay on the CN (or EN) copy. Derive the CN root from it
  // and decide the current language from location.pathname, never from SCRIPT.
  function rootCN() {
    var u = new URL(SCRIPT);
    var root = u.pathname.replace(/assets\/lang-switch\.js$/, '');
    if (/\/en\/$/.test(root)) root = root.slice(0, -3);
    return { u: u, root: root };
  }
  function target() {
    try {
      var r = rootCN(), p = location.pathname;
      if (p.indexOf(r.root) !== 0) return null;
      var rel = p.slice(r.root.length);
      var out = (rel.indexOf('en/') === 0) ? r.root + rel.slice(3) : r.root + 'en/' + rel;
      return (r.u.origin === 'null' ? 'file://' : r.u.origin) + out + location.search + location.hash;
    } catch (e) { return null; }
  }
  // Course sites deployed under a sub-path (e.g. /AcaDocs/Calculus/) point the
  // header logo (graduation cap) one level up to the Website index page.
  function fixLogo() {
    try {
      var r = rootCN(), segs = r.root.split('/').filter(function (x) { return x.length; });
      if (segs.length < 2) {
        // served from the web root on 127.0.0.1:8735 -> local Website index controller (8734)
        if (location.protocol === 'http:' && /^(localhost|127\.0\.0\.1|\[::1\])$/.test(location.hostname)) {
          var ll = document.querySelectorAll('.md-logo');
          for (var j = 0; j < ll.length; j++) ll[j].setAttribute('href', 'http://127.0.0.1:8734/index.html');
        }
        return;
      }
      var href = '/' + segs.slice(0, -1).join('/') + '/index.html';
      var logos = document.querySelectorAll('.md-logo');
      for (var i = 0; i < logos.length; i++) logos[i].setAttribute('href', href);
    } catch (e) {}
  }
  function attach() {
    if (!document.body) return;
    fixLogo();
    var href = target();
    if (!href) return;
    var r = rootCN();
    var isEn = location.pathname.indexOf(r.root + 'en/') === 0;
    var a = document.getElementById('lang-switch');
    if (!a) { a = document.createElement('a'); a.id = 'lang-switch'; document.body.appendChild(a); }
    a.href = href;
    a.textContent = isEn ? MN : 'EN';
    a.title = isEn ? '切换为中文版' : 'Switch to English';
  }
  if (window.document$ && typeof window.document$.subscribe === 'function') {
    window.document$.subscribe(attach);
  } else if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', attach);
  } else { attach(); }
  window.addEventListener('hashchange', attach);
  window.addEventListener('popstate', attach);
  setInterval(attach, 400);
})();
