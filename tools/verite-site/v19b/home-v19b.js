/* VÉRITÉ — Homepage v19 module.
   Scope: homepage only. Uses fixed product links/images (v19b); shows no prices,
   renders #vr-home, then hides native <main> and any element marked/selected as the legacy V18 homepage.
   Does not touch ttq / the TikTok pixel, cart, header or footer. */
(function () {
  'use strict';
  if (window.__VR_HOME_V19B__) return; window.__VR_HOME_V19B__ = true;

  var CFG = window.VR_HOME_CFG || {};
  // Selectors of the legacy V18 homepage layer (marquee, 01/04/05/06 numbers, fixed bottom bar, beige blocks).
  // The merging agent fills these from V18's code; elements matched get data-vr-legacy-home and are hidden by home.css.
  var LEGACY = CFG.legacySelectors || [];
  var IMG_BASE = 'https://raw.githubusercontent.com/calaveritesa-ctrl/calaverite-sites/main/src/media/retail/campaign-20261207/';
  var HERO_IMG = CFG.heroImage || (IMG_BASE + 'noir-label-closeup-b.jpg');

  var PRODUCTS = [
    { key: 'signature', lat: 'SIGNATURE', ar: 'سيجنيتشر', match: ['signature', 'سيجنيتشر'], feature: true },
    { key: 'noir',      lat: 'NOIR',      ar: 'نوار',      match: ['noir', 'نوار'], fallbackHref: '/products/verite-noir-perfume' },
    { key: 'onyx',      lat: 'ONYX',      ar: 'أونيكس',    match: ['onyx', 'أونيكس', 'اونيكس'] },
    { key: 'aurum',     lat: 'AURUM',     ar: 'أوروم',     match: ['aurum', 'أوروم', 'اوروم'] },
    { key: 'ember',     lat: 'EMBER',     ar: 'إمبر',      match: ['ember', 'embre', 'إمبر', 'امبر', 'ambre', 'amber'] }
  ];

  function isHome() {
    var p = location.pathname.replace(/\/+$/, '');
    return p === '' || p === '/ar' || p === '/en';
  }
  if (!isHome() && !CFG.forceHome) return;

  function norm(s) { return (s || '').toLowerCase().replace(/\s+/g, ' ').trim(); }

  var MEDIA = 'https://img.zid.store/img/w=900,q=82,f=auto/https://media.zid.store/431e8b7c-f423-4fc6-8e23-55fb929aecfa/';
  var FIXED = {
    signature: { href: '/products/verite-signature-perfume', img: MEDIA + '9318859b-7c71-4512-be3c-1ba6157cf9d7.png' },
    noir:      { href: '/products/verite-noir-perfume',      img: MEDIA + '9640d719-7fb6-475f-bf1c-0c023ee5cc31.webp' },
    onyx:      { href: '/products/verite-onyx-perfume',      img: MEDIA + '13246ec8-c45a-47a2-8ddf-24d59221fce3.png' },
    aurum:     { href: '/products/verite-aurum-perfume',     img: MEDIA + 'a121dfb9-c9f5-44a6-8bd7-f5078f28eb75.png' },
    ember:     { href: '/products/verite-embre-perfume',     img: MEDIA + 'be5575f3-5fa3-45ec-8a46-319b1720eb1b.png' }
  };
  function harvest() { return FIXED; }

  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }

  function build(data) {
    var root = el('section'); root.id = 'vr-home'; root.setAttribute('aria-label', 'VÉRITÉ');

    var hero = el('div', 'vr-hero');
    var media = el('div', 'vr-hero-media'); media.style.backgroundImage = 'url("' + HERO_IMG + '")';
    hero.appendChild(media);
    hero.appendChild(el('div', 'vr-hero-copy',
      '<div class="vr-wordmark vr-lat" data-vr-reveal>VÉRITÉ</div>' +
      '<p class="vr-tag" data-vr-reveal>دار عطور خاصة</p>' +
      '<a class="vr-cta" href="#vr-collection" data-vr-reveal>اكتشف المجموعة</a>'));
    root.appendChild(hero);

    root.appendChild(el('div', 'vr-statement',
      '<div class="vr-eyebrow vr-lat" data-vr-reveal>La Première Collection</div>' +
      '<h2 data-vr-reveal>خمسة عطور، خمسون مل لكل منها.<br>تُكتشف ولا تُشرح.</h2>' +
      '<div class="vr-rule" data-vr-reveal></div>'));

    var col = el('div', 'vr-collection'); col.id = 'vr-collection';
    var grid = el('div', 'vr-grid');
    PRODUCTS.forEach(function (p) {
      var d = data[p.key] || {};
      var href = d.href || p.fallbackHref || '/products';
      var a = el('a', 'vr-card' + (p.feature ? ' vr-card--feature' : '')); a.href = href; a.setAttribute('data-vr-reveal', '');
      var m = el('div', 'vr-card-media');
      if (d.img) { var im = new Image(); im.alt = p.lat; im.loading = 'lazy'; im.decoding = 'async'; im.src = d.img; m.appendChild(im); }
      else { m.appendChild(el('div', 'vr-ph vr-lat', esc(p.lat))); }
      a.appendChild(m);
      a.appendChild(el('div', 'vr-card-meta',
        '<div><span class="vr-name vr-lat">' + esc(p.lat) + '</span><span class="vr-name-ar">' + esc(p.ar) + '</span></div>' +
        '<div style="text-align:left">' + (d.price ? '<div class="vr-price">' + esc(d.price) + '</div>' : '') +
        '<div class="vr-discover">اكتشف <svg class="ic ic-w" viewBox="0 0 16 16" aria-hidden="true" focusable="false" style="display:inline-block;width:.82em;height:.82em;vertical-align:-.06em;overflow:visible;flex:none"><g fill="none" stroke="currentColor" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round" vector-effect="non-scaling-stroke"><path d="M13.5 8h-11M6.5 4l-4 4 4 4"/></g></svg></div></div>'));
      grid.appendChild(a);
    });
    col.appendChild(grid); root.appendChild(col);

    root.appendChild(el('div', 'vr-guarantee',
      '<div class="vr-guarantee-in">' +
        '<div data-vr-reveal><div class="vr-g-title">ضمان VÉRITÉ الذهبي</div><p class="vr-g-text">عيّنة مع كل طلب، جرّبها قبل فتح الزجاجة. وإن لم تناسبك، أعد الزجاجة مختومة خلال 7 أيام من الاستلام. <a href="/pages/refund-exchange-policy">السياسة</a></p></div>' +
        '<div data-vr-reveal><div class="vr-g-title">الدفع</div><p class="vr-g-text">مدى، Apple Pay، والبطاقات. أو قسّطها مع تابي وتمارا.</p></div>' +
        '<div data-vr-reveal><div class="vr-g-title">الشحن</div><p class="vr-g-text">إلى جميع مدن المملكة. <a href="/shipping-and-payment">التفاصيل</a></p></div>' +
      '</div>'));

    root.appendChild(el('div', 'vr-closing',
      '<div class="vr-wordmark vr-lat" data-vr-reveal>VÉRITÉ</div><p data-vr-reveal>دار عطور خاصة</p>'));
    return root;
  }

  function reveal(root) {
    var items = root.querySelectorAll('[data-vr-reveal]');
    if (!('IntersectionObserver' in window)) { items.forEach(function (n) { n.classList.add('vr-in'); }); return; }
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('vr-in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    items.forEach(function (n, i) { n.style.transitionDelay = Math.min(i % 4, 3) * 120 + 'ms'; io.observe(n); });
  }

  function mount() {
    try {
      if (document.getElementById('vr-home')) return;
      var data = harvest();
      var root = build(data);
      var header = document.querySelector('header') || document.querySelector('.sticky.top-0');
      if (header && header.parentNode) header.parentNode.insertBefore(root, header.nextSibling);
      else document.body.insertBefore(root, document.body.firstChild);
      LEGACY.forEach(function (sel) {
        try { document.querySelectorAll(sel).forEach(function (n) { if (!root.contains(n)) n.setAttribute('data-vr-legacy-home', ''); }); } catch (e) {}
      });
      document.documentElement.classList.add('vr-h19');
      document.documentElement.classList.remove('vr-is-home');
      requestAnimationFrame(function () { root.classList.add('vr-ready'); reveal(root); });
    } catch (err) {
      // Fail safe: never leave the page hidden.
      document.documentElement.classList.remove('vr-h19', 'vr-is-home');
      if (window.console) console.warn('[VR home v19]', err);
    }
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mount); else mount();
})();
