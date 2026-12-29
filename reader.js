/* Ninth Hour: words that fit the screen, on every page of ninthhour.org and in the web app.
   1. A phone whose browser asks for "Desktop site" lays pages out for a computer, 980 wide, with tiny words. Put that right.
   2. Stretching with two fingers makes the words bigger and wraps them inside the screen, instead of pushing them off it.
   3. A- and A+ do the same by a tap, and the size is remembered. (In the web app the buttons are in Settings, Easy reading.) */
(function () {
  var d = document.documentElement, KEY = 'nh-size', MIN = 1, MAX = 3;
  var inApp = /^\/app(\/|$)/.test(location.pathname);
  var touch = navigator.maxTouchPoints > 0;
  var fit = 1, size = 1, extra = null;
  try { size = Math.min(MAX, Math.max(MIN, parseFloat(localStorage.getItem(KEY)) || 1)); } catch (e) {}

  function desktopFit() {
    if (!touch) return 1;
    var w = window.innerWidth, h = window.innerHeight, tall = h > w;
    var dev = tall ? Math.min(screen.width, screen.height) : Math.max(screen.width, screen.height);
    if (dev && w / dev > 1.3) return w / dev;
    // Some browsers hide the real screen in desktop mode: a tall touch screen that says it is a Linux computer 980 wide is a phone.
    if (/X11; Linux/.test(navigator.userAgent) && w >= 900 && w <= 1100 && h > w * 1.3) return w / 400;
    return 1;
  }
  var zoom = function () { return fit * size; };

  /* The web app measures the window itself, so it has to be told the size that is left. */
  if (inApp && window.VisualViewport && !window.nhViewport) {
    window.nhViewport = true;
    ['width', 'height'].forEach(function (k) {
      var own = Object.getOwnPropertyDescriptor(VisualViewport.prototype, k);
      if (own && own.get) Object.defineProperty(VisualViewport.prototype, k, { configurable: true, get: function () { return own.get.call(this) / (window.nhZoom || 1); } });
    });
  }

  /* Rules for narrow screens go by the window, not by the size of the words, so use them when the words leave little room. */
  function narrowRules() {
    if (extra) { extra.remove(); extra = null; }
    if (zoom() <= 1.01) return;
    var room = window.innerWidth / zoom(), css = '';
    for (var i = 0; i < document.styleSheets.length; i++) {
      var rules; try { rules = document.styleSheets[i].cssRules; } catch (e) { continue; }
      for (var j = 0; j < rules.length; j++) {
        var m = rules[j].media && /max-width:\s*(\d+)px/.exec(rules[j].media.mediaText);
        if (m && room <= +m[1] && !window.matchMedia(rules[j].media.mediaText).matches)
          for (var k = 0; k < rules[j].cssRules.length; k++) css += rules[j].cssRules[k].cssText;
      }
    }
    if (!inApp && size > 1.01) {
      // Nothing may be wider than the screen, and a very long word breaks rather than runs off it.
      css += 'body :not(.shots img){max-width:100%;min-width:0}body *{overflow-wrap:anywhere}.shots img{max-width:none}';
      if (room < 300) css += 'main,.wrap,.legal{padding-left:12px!important;padding-right:12px!important}.box,.card,blockquote{padding:12px!important}h1{font-size:30px!important}h2{font-size:24px!important}.cats,.grid,.hours,.price{grid-template-columns:minmax(0,1fr)!important}header .wrap{height:auto!important;flex-wrap:wrap;padding-top:8px;padding-bottom:8px}.item{flex-direction:column}.item img{width:100%!important;aspect-ratio:16/9}';
    }
    if (!inApp && size > 1.01 && room < 200) css += 'h1{font-size:23px!important}h2{font-size:20px!important}';
    if (css) { extra = document.createElement('style'); extra.textContent = css; document.head.appendChild(extra); }
  }
  function apply(done) {
    window.nhZoom = zoom();
    d.style.zoom = zoom() === 1 ? '' : zoom();
    d.style.setProperty('--nh-size', size);
    if (done) { narrowRules(); if (inApp) window.dispatchEvent(new Event('resize')); }
  }
  function save() { try { localStorage.setItem(KEY, String(Math.round(size * 100) / 100)); } catch (e) {} }

  /* Browsers differ: some measure in screen dots, some in the page's own enlarged ones. */
  var at = function (y) { return y * d.getBoundingClientRect().width / window.innerWidth; };

  /* Keep the line being read where it is while everything around it grows. */
  function keep(x, y, work) {
    var el = inApp ? null : document.elementFromPoint(x, y), before = el && el.getBoundingClientRect();
    var part = before && before.height ? (at(y) - before.top) / before.height : 0;
    work();
    if (!el || el === d || el === document.body) return;
    var now = el.getBoundingClientRect();
    window.scrollBy(0, now.top + part * now.height - at(y));
  }
  function change(next, x, y) {
    next = Math.min(MAX, Math.max(MIN, next));
    if (next !== size) keep(x, y, function () { size = next; apply(false); });
  }

  fit = desktopFit();
  d.style.setProperty('-webkit-text-size-adjust', '100%');
  d.style.setProperty('text-size-adjust', '100%');
  apply(false);

  if (touch) {
    var from = 0, start = 1, frame = 0;
    var gap = function (t) { return Math.hypot(t[0].clientX - t[1].clientX, t[0].clientY - t[1].clientY); };
    document.addEventListener('touchstart', function (e) {
      if (e.touches.length === 2) { from = gap(e.touches); start = size; }
    }, { passive: true });
    document.addEventListener('touchmove', function (e) {
      if (e.touches.length !== 2 || !from) return;
      if (e.cancelable) e.preventDefault();
      var t = e.touches, next = start * gap(t) / from;
      var x = (t[0].clientX + t[1].clientX) / 2, y = (t[0].clientY + t[1].clientY) / 2;
      if (frame) return;
      frame = requestAnimationFrame(function () { frame = 0; change(next, x, y); });
    }, { passive: false });
    document.addEventListener('touchend', function (e) {
      if (!from || e.touches.length > 1) return;
      from = 0; keep(window.innerWidth / 2, window.innerHeight / 2, function () { apply(true); }); save();
    }, { passive: true });
    document.addEventListener('gesturestart', function (e) { e.preventDefault(); }, { passive: false });
  }
  var turned = 0;
  window.addEventListener('resize', function (e) {
    if (!e.isTrusted) return;
    clearTimeout(turned);
    turned = setTimeout(function () { var f = desktopFit(); if (Math.abs(f - fit) > 0.05) { fit = f; } apply(true); }, 150);
  });

  var WORDS = {
    en: ['Smaller words', 'Bigger words'], fr: ['Mots plus petits', 'Mots plus grands'], tw: ['Nsɛm nketewa', 'Nsɛm akɛseɛ'],
    de: ['Kleinere Wörter', 'Größere Wörter'], pt: ['Palavras menores', 'Palavras maiores'], sw: ['Maneno madogo', 'Maneno makubwa'],
    ar: ['كلمات أصغر', 'كلمات أكبر'], he: ['מילים קטנות יותר', 'מילים גדולות יותר']
  };
  function buttons() {
    apply(true);
    if (inApp || document.getElementById('nh-size')) return;
    var w = WORDS[(d.lang || 'en').slice(0, 2)] || WORDS.en, bar = document.createElement('div');
    bar.id = 'nh-size'; bar.dir = 'ltr'; bar.setAttribute('role', 'group');
    var look = document.createElement('style');
    look.textContent = '#nh-size{position:fixed;left:0;right:0;bottom:0;z-index:40;display:flex;justify-content:center;gap:10px;padding:7px 12px calc(7px + env(safe-area-inset-bottom,0px));zoom:calc(1/var(--nh-size,1));background:#0B1026;border-top:1px solid rgba(245,196,81,.45)}'
      + '#nh-size button{border:0;border-radius:999px;background:#F5C451;color:#1B1236;width:96px;height:46px;font:800 19px/1 system-ui,sans-serif;cursor:pointer;touch-action:manipulation}'
      + '#nh-size button+button{font-size:25px}#nh-size button:disabled{opacity:.4}#nh-size button:focus-visible{outline:3px solid #fff;outline-offset:2px}'
      + 'body{padding-bottom:calc(64px/var(--nh-size,1))!important}@media print{#nh-size{display:none}}';
    document.head.appendChild(look);
    [['A−', 1 / 1.2], ['A+', 1.2]].forEach(function (b, i) {
      var el = document.createElement('button');
      el.type = 'button'; el.textContent = b[0]; el.setAttribute('aria-label', w[i]); el.title = w[i];
      el.onclick = function () { keep(window.innerWidth / 2, window.innerHeight / 3, function () { size = Math.min(MAX, size * b[1]); if (size < 1.05) size = MIN; apply(true); }); save(); sync(); };
      bar.appendChild(el);
    });
    function sync() { bar.children[0].disabled = size <= MIN; bar.children[1].disabled = size >= MAX; }
    document.addEventListener('touchend', sync, { passive: true });
    sync();
    document.body.appendChild(bar);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', buttons); else buttons();
})();
