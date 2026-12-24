(function(){var s=document.createElement("style");s.id="vr-h19-css";s.textContent="\nhtml.vr-h19 #vr-home{\n  --vr-black:#0b0b0b; --vr-ink:#141312; --vr-ivory:#efe9df; --vr-ivory-dim:rgba(239,233,223,.62);\n  --vr-amber:#c9a46a; --vr-line:rgba(239,233,223,.14);\n  --vr-serif-lat:'Cormorant Garamond',Georgia,serif; --vr-serif-ar:'Amiri','Times New Roman',serif;\n  background:var(--vr-black); color:var(--vr-ivory); direction:rtl;\n  font-family:var(--vr-serif-ar); -webkit-font-smoothing:antialiased; overflow:hidden;\n}\nhtml.vr-h19 #vr-home *{box-sizing:border-box;margin:0;padding:0}\nhtml.vr-h19 #vr-home a{color:inherit;text-decoration:none}\nhtml.vr-h19 #vr-home .vr-lat{font-family:var(--vr-serif-lat);direction:ltr;unicode-bidi:isolate}\n\n/* Hero */\nhtml.vr-h19 #vr-home .vr-hero{position:relative;height:min(92vh,980px);min-height:560px;display:flex;align-items:flex-end;justify-content:center;isolation:isolate;overflow:hidden;background:#0b0b0b}\nhtml.vr-h19 #vr-home .vr-hero-media{position:absolute;inset:-2px;z-index:-2;background-size:cover;background-position:center 30%;filter:brightness(.62) contrast(1.08) saturate(.85);transform:scale(1.06);transition:transform 14s cubic-bezier(.2,.6,.2,1)}\nhtml.vr-h19 #vr-home.vr-ready .vr-hero-media{transform:scale(1)}\nhtml.vr-h19 #vr-home .vr-hero::after{content:\"\";position:absolute;inset:0;z-index:-1;background:radial-gradient(90% 60% at 50% 78%,rgba(11,11,11,.85) 0%,rgba(11,11,11,.35) 60%,rgba(11,11,11,0) 100%),linear-gradient(180deg,rgba(11,11,11,.35) 0%,rgba(11,11,11,.45) 50%,rgba(11,11,11,.97) 100%)}\nhtml.vr-h19 #vr-home .vr-hero-copy{text-align:center;padding:0 24px 12vh}\nhtml.vr-h19 #vr-home .vr-wordmark{font-family:var(--vr-serif-lat);font-weight:300;font-size:clamp(44px,8vw,112px);letter-spacing:.32em;margin-inline-start:.32em;line-height:1}\nhtml.vr-h19 #vr-home .vr-tag{margin-top:22px;font-size:clamp(17px,2vw,22px);color:var(--vr-ivory-dim)}\nhtml.vr-h19 #vr-home .vr-cta{display:inline-block;margin-top:40px;padding:14px 34px;border:1px solid rgba(239,233,223,.55);font-size:16px;letter-spacing:.02em;transition:background .6s,color .6s,border-color .6s}\nhtml.vr-h19 #vr-home .vr-cta:hover{background:var(--vr-ivory);color:var(--vr-black);border-color:var(--vr-ivory)}\n\n/* Statement */\nhtml.vr-h19 #vr-home .vr-statement{max-width:760px;margin:0 auto;padding:clamp(96px,14vw,180px) 24px clamp(72px,10vw,140px);text-align:center}\nhtml.vr-h19 #vr-home .vr-eyebrow{font-family:var(--vr-serif-lat);font-size:13px;letter-spacing:.42em;color:var(--vr-amber);text-transform:uppercase}\nhtml.vr-h19 #vr-home .vr-statement h2{margin-top:26px;font-weight:400;font-size:clamp(26px,3.4vw,40px);line-height:1.6}\nhtml.vr-h19 #vr-home .vr-rule{width:56px;height:1px;background:var(--vr-amber);margin:34px auto 0;opacity:.7}\n\n/* Collection */\nhtml.vr-h19 #vr-home .vr-collection{max-width:1320px;margin:0 auto;padding:0 clamp(20px,4vw,56px) clamp(96px,12vw,160px)}\nhtml.vr-h19 #vr-home .vr-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(20px,3vw,44px)}\nhtml.vr-h19 #vr-home .vr-card--feature{grid-column:1/-1}\nhtml.vr-h19 #vr-home .vr-card{display:block;position:relative}\nhtml.vr-h19 #vr-home .vr-card-media{position:relative;aspect-ratio:4/5;background:var(--vr-ink);overflow:hidden}\nhtml.vr-h19 #vr-home .vr-card--feature .vr-card-media{aspect-ratio:16/9}\nhtml.vr-h19 #vr-home .vr-card-media img{width:100%;height:100%;object-fit:cover;transition:transform 2.4s cubic-bezier(.2,.6,.2,1),opacity 1.2s}\nhtml.vr-h19 #vr-home .vr-card:hover .vr-card-media img{transform:scale(1.035)}\nhtml.vr-h19 #vr-home .vr-card-media .vr-ph{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:var(--vr-serif-lat);letter-spacing:.3em;font-size:22px;color:rgba(239,233,223,.35);background:radial-gradient(120% 90% at 50% 40%,#1b1916 0%,#0b0b0b 70%)}\nhtml.vr-h19 #vr-home .vr-card-meta{display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:20px 2px 0;border-top:1px solid transparent}\nhtml.vr-h19 #vr-home .vr-name{font-family:var(--vr-serif-lat);font-weight:400;font-size:clamp(20px,2vw,26px);letter-spacing:.24em}\nhtml.vr-h19 #vr-home .vr-name-ar{display:block;font-family:var(--vr-serif-ar);font-size:15px;letter-spacing:0;color:var(--vr-ivory-dim);margin-top:6px}\nhtml.vr-h19 #vr-home .vr-price{font-size:15px;color:var(--vr-ivory-dim);white-space:nowrap}\nhtml.vr-h19 #vr-home .vr-discover{font-size:14px;color:var(--vr-amber);opacity:0;transform:translateY(4px);transition:opacity .8s,transform .8s}\nhtml.vr-h19 #vr-home .vr-card:hover .vr-discover{opacity:1;transform:none}\n\n/* Guarantee */\nhtml.vr-h19 #vr-home .vr-guarantee{border-top:1px solid var(--vr-line);border-bottom:1px solid var(--vr-line)}\nhtml.vr-h19 #vr-home .vr-guarantee-in{max-width:1100px;margin:0 auto;padding:clamp(56px,7vw,88px) 24px;display:grid;grid-template-columns:repeat(3,1fr);gap:40px;text-align:center}\nhtml.vr-h19 #vr-home .vr-g-title{font-size:20px}\nhtml.vr-h19 #vr-home .vr-g-text{margin-top:10px;font-size:15px;line-height:1.9;color:var(--vr-ivory-dim)}\nhtml.vr-h19 #vr-home .vr-g-text a{border-bottom:1px solid rgba(201,164,106,.5)}\n\n/* Closing */\nhtml.vr-h19 #vr-home .vr-closing{padding:clamp(96px,12vw,160px) 24px;text-align:center}\nhtml.vr-h19 #vr-home .vr-closing .vr-wordmark{font-size:clamp(30px,4vw,52px)}\nhtml.vr-h19 #vr-home .vr-closing p{margin-top:18px;color:var(--vr-ivory-dim);font-size:16px}\n\n/* Reveal motion */\nhtml.vr-h19 #vr-home [data-vr-reveal]{opacity:0;transform:translateY(18px);transition:opacity 1.4s cubic-bezier(.2,.6,.2,1),transform 1.4s cubic-bezier(.2,.6,.2,1)}\nhtml.vr-h19 #vr-home [data-vr-reveal].vr-in{opacity:1;transform:none}\n@media (prefers-reduced-motion:reduce){\n  html.vr-h19 #vr-home [data-vr-reveal]{opacity:1;transform:none;transition:none}\n  html.vr-h19 #vr-home .vr-hero-media{transform:none;transition:none}\n}\n\n/* Mobile */\n@media (max-width:720px){\n  html.vr-h19 #vr-home .vr-hero{height:86vh;min-height:520px}\n  html.vr-h19 #vr-home .vr-wordmark{letter-spacing:.22em;margin-inline-start:.22em}\n  html.vr-h19 #vr-home .vr-grid{grid-template-columns:1fr}\n  html.vr-h19 #vr-home .vr-card--feature .vr-card-media{aspect-ratio:4/5}\n  html.vr-h19 #vr-home .vr-discover{opacity:1;transform:none}\n  html.vr-h19 #vr-home .vr-guarantee-in{grid-template-columns:1fr;gap:34px}\n}\n\n/* Hide native homepage content + legacy V18 homepage layer, only while v19 is active on the homepage */\nhtml.vr-h19 main,\nhtml.vr-h19 [data-vr-legacy-home]{display:none !important}\n";document.head.appendChild(s);window.VR_HOME_CFG={forceHome:true,legacySelectors:["#VERITE_MAISON_V18",".v18-dock",".v18-progress",".v18-sheet"]};/* VÉRITÉ — Homepage v19 module.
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
})();