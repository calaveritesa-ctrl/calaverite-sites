
/* ==== VERITE SITE v19 — single release 2026-12-07 — appended after MAISON V18. Roll back by deleting everything from this line to END VERITE SITE v19. ==== */
try{(function(){var p=location.pathname.replace(/\/+$/,'');if(p===''||p==='/ar'||p==='/en'){var d=document.documentElement;d.classList.add('vr-is-home');setTimeout(function(){d.classList.remove('vr-is-home')},2500);}})();}catch(e){}
try{(function(){if(document.getElementById("vr-antiflash-css"))return;var s=document.createElement('style');s.id="vr-antiflash-css";s.textContent="html.vr-is-home main{opacity:0!important}html.vr-is-home body{background:#0b0b0b}";(document.head||document.documentElement).appendChild(s);})();}catch(e){}
try{window.VR_HOME_CFG=window.VR_HOME_CFG||{heroImage:'https://raw.githubusercontent.com/calaveritesa-ctrl/calaverite-sites/main/src/media/retail/verite/hero-1600.jpg',legacySelectors:[".v18-hero", ".v18-trust", ".v18-collection", ".v18-editorial", ".v18-finder", ".v18-guarantee", ".v18-reassurance", ".v18-faq", ".v18-final", ".v18-dock", ".v18-sheet", ".v18-progress"]};}catch(e){}
/* -- foundation -- */

/* ==== VERITE LAYER v1 — 2026-12-07 — appended after MAISON V18. Remove this whole block to roll back. ==== */
(function () {
  if (window.__VR_LAYER_V1__) return; window.__VR_LAYER_V1__ = true;
  var d = document;

  // 1) Fonts (Amiri for Arabic, Cormorant Garamond for Latin)
  if (!d.getElementById('vr-layer-fonts')) {
    var lk = d.createElement('link'); lk.id = 'vr-layer-fonts'; lk.rel = 'stylesheet';
    lk.href = 'https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Cormorant+Garamond:wght@400;500;600&display=swap';
    d.head.appendChild(lk);
  }

  // 2) Styles
  var css = [
    ':root{--vr-ink:#0B0B0B;--vr-ivory:#F6F2EB;--vr-ivory2:#EFE9DF;--vr-amber:#A7783C;--vr-line:rgba(11,11,11,.10);--vr-ar:"Amiri","IBM Plex Sans Arabic",serif;--vr-lat:"Cormorant Garamond","Amiri",serif}',
    /* typography */
    'body{font-family:var(--vr-ar)!important;letter-spacing:0}',
    'h1,h2,h3,h4,.v18-section-title{font-family:var(--vr-ar)!important;font-weight:400!important}',
    'input,select,textarea,button,[class*="tabby"],[class*="tamara"]{font-family:"IBM Plex Sans Arabic",sans-serif}',
    /* header */
    'header,.sticky.top-0{background:rgba(246,242,235,.94)!important;backdrop-filter:blur(8px)}',
    'header a,header nav a{font-family:var(--vr-ar)!important;font-size:16px!important}',
    /* announcement bar: calmer */
    '[class*="announcement"]{background:var(--vr-ink)!important;color:var(--vr-ivory2)!important;font-family:var(--vr-ar)!important;font-size:13px!important;letter-spacing:.02em}',
    /* product page */
    '.product-details-column h1{font-family:var(--vr-lat),var(--vr-ar)!important;font-size:clamp(30px,3.4vw,44px)!important;line-height:1.25!important;letter-spacing:.02em}',
    '.product-details-column [class*="text-2xl"],.product-details-column [class*="price"]{font-family:var(--vr-ar)!important}',
    '.product-details-column{gap:22px!important}',
    '#product-form button[type=submit]{background:var(--vr-ink)!important;color:var(--vr-ivory)!important;border-radius:0!important;min-height:54px;font-family:var(--vr-ar)!important;font-size:17px!important;letter-spacing:.02em}',
    '#product-form .rounded,#product-form [class*="rounded"]{border-radius:2px!important}',
    /* hide store-like noise */
    '[class*="bg-[#6f42c1]"]{display:none!important}',
    '.vr-hide{display:none!important}',
    /* product cards across the site */
    '[class*="product-card"] h3,[class*="product-card"] [class*="title"]{font-family:var(--vr-lat),var(--vr-ar)!important;letter-spacing:.12em}',
    /* cart */
    '[class*="cart"] h1,[class*="cart"] h2{font-family:var(--vr-ar)!important}',
    /* footer */
    'footer.bg-secondary,footer{background:var(--vr-ink)!important;color:var(--vr-ivory2)!important}',
    'footer a,footer p,footer span,footer h3,footer h4{color:var(--vr-ivory2)!important}',
    'footer a:hover{color:#C9A06A!important}',
    'footer svg{color:var(--vr-ivory2)!important}',
    /* homepage (V18) */
    '.v18-card-index,.v18-editorial-num{display:none!important}',
    '.v18-dock{display:none!important}',
    '.v18-reassurance{display:none!important}',
    '.v18-section-title{letter-spacing:0!important}',
    /* motion respect */
    '@media (prefers-reduced-motion:reduce){*{animation-duration:.01ms!important;transition-duration:.01ms!important}}',
    /* mobile */
    '@media (max-width:768px){.product-details-column h1{font-size:30px!important}#product-form button[type=submit]{min-height:52px}}'
  ].join('\n');
  if (!d.getElementById('vr-layer-css')) {
    var st = d.createElement('style'); st.id = 'vr-layer-css'; st.textContent = css; d.head.appendChild(st);
  }

  // 3) Text corrections (banned phrases) + noise removal, run a few times while the page settles
  var REPL = [
    [/ليترك بصمة وأثراً يأسر الحواس/g, ''],
    [/انطباع لا يُنسى/g, 'حضور يبقى'],
    [/الذي لا يُنسى/g, ''],
    [/لا تُنسى/g, 'تبقى'],
    [/يترك بصمة/g, 'يبقى'],
    [/الفخامة/g, 'الدقة'],
    [/بريميوم/g, ''],
    [/لا يُنسى/g, 'يبقى'],
    [/يترك أثراً/g, 'يبقى'],
    [/الفخامة هنا في التفاصيل\./g, 'كل شيء هنا في التفاصيل.'],
    [/عطور فاخرة/g, 'دار عطور خاصة'],
    [/فاخرة/g, 'خاصة'],
    [/فاخر/g, 'خاص']
  ];
  function fixText(root) {
    var w = d.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
      acceptNode: function (n) { var p = n.parentNode && n.parentNode.nodeName; return (p === 'SCRIPT' || p === 'STYLE' || p === 'TEXTAREA') ? 2 : 1; }
    });
    var n; while ((n = w.nextNode())) {
      var t = n.nodeValue, o = t;
      for (var i = 0; i < REPL.length; i++) t = t.replace(REPL[i][0], REPL[i][1]);
      if (t !== o) n.nodeValue = t.replace(/\s{2,}/g, ' ').replace(/ ،/g, '،').replace(/ \./g, '.');
    }
  }
  function tidy() {
    if (/عطور فاخرة/.test(d.title)) d.title = d.title.replace(/عطور فاخرة/g, 'دار عطور خاصة');
    var main = d.querySelector('main') || d.body;
    fixText(main); var f = d.querySelector('footer'); if (f) fixText(f);
    // SKU line and share row on product pages
    d.querySelectorAll('.product-details-column span').forEach(function (s) {
      if (/^\s*SKU\b/i.test(s.textContent || '')) s.classList.add('vr-hide');
    });
    d.querySelectorAll('#product-form div').forEach(function (dv) {
      var sp = dv.querySelector(':scope > span');
      if (sp && /مشاركة المنتج|Share/i.test(sp.textContent || '')) dv.classList.add('vr-hide');
    });
    // Footer email (in case cached settings still render the old one)
    d.querySelectorAll('a[href^="mailto:"]').forEach(function (a) {
      if (/calaverite-sa\.com/i.test(a.getAttribute('href'))) { a.setAttribute('href', 'mailto:retail@calaverite.sa'); a.textContent = 'retail@calaverite.sa'; }
    });
  }
  function run() { try { tidy(); } catch (e) {} }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', run); else run();
  [600, 1800, 4000].forEach(function (ms) { setTimeout(run, ms); });
})();
/* ==== END VERITE LAYER v1 ==== */

/* -- product + cart -- */
try{(function(){if(document.getElementById("vr-pdp-cart"))return;var s=document.createElement('style');s.id="vr-pdp-cart";s.textContent="/* V\u00c9RIT\u00c9 \u2014 product pages (all scents) + cart. Scoped: html.vr-pdp / html.vr-cart only (classes set by product.js). */\n:root{--vr-ink:#0d0d0d;--vr-ivory:#f6f1e8;--vr-ivory-2:#efe8dc;--vr-amber:#b8965a;--vr-amber-d:#8a6d3b;--vr-line:rgba(13,13,13,.12);\n  --vr-serif-ar:\"Amiri\",serif;--vr-serif-lat:\"Cormorant Garamond\",\"Amiri\",serif}\n\n/* ---------- Product page ---------- */\nhtml.vr-pdp body{background:var(--vr-ivory)!important;color:var(--vr-ink)}\nhtml.vr-pdp .vr-hide{display:none!important}\nhtml.vr-pdp .vr-title{font-family:var(--vr-serif-ar)!important;font-weight:400!important;font-size:clamp(26px,3.2vw,40px)!important;letter-spacing:.01em;line-height:1.3!important;color:var(--vr-ink)!important;margin:6px 0 10px!important}\nhtml.vr-pdp .vr-price{font-family:var(--vr-serif-lat)!important;font-size:clamp(20px,2.2vw,26px)!important;font-weight:500!important;color:var(--vr-ink)!important;letter-spacing:.02em}\nhtml.vr-pdp .vr-gallery{background:var(--vr-ivory-2)!important;border-radius:2px;overflow:hidden}\nhtml.vr-pdp .vr-gallery img{object-fit:contain!important;background:var(--vr-ivory-2)!important;max-height:78vh}\nhtml.vr-pdp .vr-atc{background:var(--vr-ink)!important;color:var(--vr-ivory)!important;border:1px solid var(--vr-ink)!important;border-radius:2px!important;\n  font-family:var(--vr-serif-ar)!important;font-size:17px!important;letter-spacing:.04em;min-height:52px;box-shadow:none!important;transition:background .35s ease,color .35s ease}\nhtml.vr-pdp .vr-atc:hover{background:transparent!important;color:var(--vr-ink)!important}\nhtml.vr-pdp .vr-atc:focus-visible{outline:2px solid var(--vr-amber);outline-offset:3px}\nhtml.vr-pdp .vr-desc, html.vr-pdp .vr-desc *{font-family:var(--vr-serif-ar)!important;line-height:1.95!important}\nhtml.vr-pdp .vr-desc{font-size:16px;color:#2a2a2a}\nhtml.vr-pdp .vr-section-h{font-family:var(--vr-serif-ar)!important;font-weight:400!important;letter-spacing:.02em;border-bottom:1px solid var(--vr-line);padding-bottom:8px}\n\n/* Golden Guarantee (keeps the existing #vr-guarantee block, only refines it) */\nhtml.vr-pdp #vr-guarantee{background:transparent;border:1px solid rgba(184,150,90,.45)!important;border-radius:2px!important;font-family:var(--vr-serif-ar)!important}\n\n/* Delivery line (hidden until a confirmed figure is configured in product.js) */\nhtml.vr-pdp #vr-delivery{font-family:var(--vr-serif-ar);font-size:14px;color:#3a3a3a;margin:8px 0 2px;display:flex;gap:8px;align-items:center}\nhtml.vr-pdp #vr-delivery::before{content:\"\";width:18px;height:1px;background:var(--vr-amber);display:inline-block}\nhtml.vr-pdp #vr-delivery[hidden]{display:none!important}\n\n/* ---------- Cart ---------- */\nhtml.vr-cart body{background:var(--vr-ivory)!important;color:var(--vr-ink)}\nhtml.vr-cart .vr-hide{display:none!important}\nhtml.vr-cart h1,html.vr-cart h2,html.vr-cart h3{font-family:var(--vr-serif-ar)!important;font-weight:400!important;letter-spacing:.01em}\nhtml.vr-cart .vr-cart-item-title{font-family:var(--vr-serif-ar)!important;font-size:18px!important}\nhtml.vr-cart .vr-cart-total{font-family:var(--vr-serif-lat)!important;font-size:22px!important;font-weight:500!important}\nhtml.vr-cart .vr-checkout{background:var(--vr-ink)!important;color:var(--vr-ivory)!important;border:1px solid var(--vr-ink)!important;border-radius:2px!important;\n  font-family:var(--vr-serif-ar)!important;font-size:17px!important;min-height:52px;box-shadow:none!important}\nhtml.vr-cart .vr-checkout:hover{background:transparent!important;color:var(--vr-ink)!important}\n\n/* ---------- Mobile ---------- */\n@media (max-width:600px){\n  html.vr-pdp .vr-atc, html.vr-cart .vr-checkout{width:100%}\n  html.vr-pdp .vr-gallery img{max-height:62vh}\n  html.vr-pdp .vr-desc{font-size:15px}\n}\n@media (prefers-reduced-motion:reduce){html.vr-pdp .vr-atc,html.vr-cart .vr-checkout{transition:none}}\n";(document.head||document.documentElement).appendChild(s);})();}catch(e){}
try{
/* VÉRITÉ — product pages (all scents) + cart module.
   Non-destructive: only adds classes, hides decorative nodes (display:none), inserts two small blocks.
   Never removes nodes, never intercepts clicks/forms, so pixel (ViewContent/AddToCart) and add-to-cart flow untouched. */
(function(){
  'use strict';
  var CFG = {
    // Fill ONLY after Sultan confirms the figure (SMSA). Empty string = line stays hidden.
    DELIVERY_TEXT: '',
    GUARANTEE_TITLE: 'ضمان VÉRITÉ الذهبي',
    GUARANTEE_TEXT: 'عيّنة مع كل طلب — جرّبها قبل فتح الزجاجة. وإن ما ناسبتك، أرجع الزجاجة مختومة وغير مستخدمة خلال 7 أيام من الاستلام.',
    POLICY_URL: '/pages/refund-exchange-policy'
  };
  var path = location.pathname;
  var isPDP = /^\/products\//.test(path);
  var isCart = /^\/cart\/?$/.test(path);
  if(!isPDP && !isCart) return;
  var root = document.documentElement;
  root.classList.add(isPDP ? 'vr-pdp' : 'vr-cart');

  function txt(el){ return (el.textContent||'').replace(/\s+/g,' ').trim(); }
  function add(el,c){ if(el && !el.classList.contains(c)) el.classList.add(c); }
  function hide(el){ add(el,'vr-hide'); }
  function each(sel,fn){ Array.prototype.forEach.call(document.querySelectorAll(sel),fn); }
  function isPurple(el){
    var c = getComputedStyle(el).backgroundColor.match(/\d+/g); if(!c) return false;
    var r=+c[0],g=+c[1],b=+c[2]; return b>120 && r>70 && g<110 && b>g+40; // violet/purple tones
  }

  function ensureFonts(){
    if(document.getElementById('vr-fonts')) return;
    var l=document.createElement('link'); l.id='vr-fonts'; l.rel='stylesheet';
    l.href='https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Cormorant+Garamond:wght@400;500;600&display=swap';
    document.head.appendChild(l);
  }

  function main(){ return document.querySelector('main') || document.body; }

  function pdp(){
    var m = main();
    // Title
    var h1 = m.querySelector('h1'); add(h1,'vr-title');
    // Price: first short element containing the riyal sign near the title
    var priceEl = null;
    Array.prototype.some.call(m.querySelectorAll('span,div,p,strong,bdi'), function(el){
      var t = txt(el);
      if(el.children.length<=2 && t.length<24 && /(ر\.س|SAR|﷼)/.test(t) && /\d/.test(t)){ priceEl=el; return true; }
    });
    add(priceEl,'vr-price');
    // Badge «الأكثر طلباً» + any purple pill badge in the product area
    each('main span, main div, main a, main label', function(el){
      var t = txt(el);
      if(el.children.length===0 && /^الأكثر\s*طلب/.test(t)) hide(el.closest('[class*="badge"],[class*="label"],[class*="tag"]')||el);
      else if(el.children.length===0 && t.length>0 && t.length<20 && isPurple(el)) hide(el);
    });
    // SKU row
    each('main span, main div, main p, main li, main dt, main th', function(el){
      if(el.children.length===0 && /^(SKU|رمز المنتج)\s*:?$/i.test(txt(el))){
        var row = el.parentElement; if(row && txt(row).length<60) hide(row); else hide(el);
      }
    });
    // Share links (WhatsApp / X / Facebook)
    each('main a[href*="wa.me"], main a[href*="api.whatsapp"], main a[href*="twitter.com/intent"], main a[href*="x.com/intent"], main a[href*="facebook.com/sharer"]', function(a){
      var box = a.closest('[class*="share"]') || a.parentElement;
      if(box && box.querySelectorAll('a').length<=6) hide(box); else hide(a);
    });
    // Add-to-cart buttons (style only)
    each('main button, main a[role="button"], main input[type="submit"]', function(b){
      if(/أضف\s*(إلى\s*ال|لل|ل\s*ال)سلة|Add to cart/i.test(txt(b)||b.value||'')) add(b,'vr-atc');
    });
    // Gallery: container of the largest image in the upper product area
    var best=null, area=0;
    each('main img', function(img){
      var r = img.getBoundingClientRect(); var a = r.width*r.height;
      if(r.top < 1400 && a > area){ area=a; best=img; }
    });
    if(best) add(best.closest('figure,[class*="gallery"],[class*="slider"],[class*="image"]')||best.parentElement,'vr-gallery');
    // Description + section headings
    each('main h2, main h3, main h4', function(h){ if(/المميزات|التفاصيل|الوصف|قد يعجبك/.test(txt(h))) add(h,'vr-section-h'); });
    var d = m.querySelector('[class*="description"]'); add(d,'vr-desc');

    // Golden Guarantee: keep existing (#vr-guarantee from NOIR snippet); add the same block on other scents
    var anchor = document.querySelector('tamara-widget, .tamara-product-widget') || document.querySelector('.tabby-product-widget');
    if(!document.getElementById('vr-guarantee')){
      var host = anchor ? anchor.parentElement : (priceEl ? priceEl.parentElement : null);
      if(host){
        var box=document.createElement('div'); box.id='vr-guarantee'; box.dir='rtl';
        box.style.cssText='margin:14px 0 6px;padding:14px 16px;border:1px solid rgba(184,150,90,.45);border-radius:2px;font-family:Amiri,serif;line-height:1.75';
        var h=document.createElement('div'); h.textContent=CFG.GUARANTEE_TITLE; h.style.cssText='font-weight:700;font-size:15px;margin-bottom:4px;color:#8a6d3b';
        var p=document.createElement('div'); p.textContent=CFG.GUARANTEE_TEXT; p.style.cssText='font-size:14px';
        var a=document.createElement('a'); a.href=CFG.POLICY_URL; a.textContent='سياسة الاستبدال والإرجاع'; a.style.cssText='display:inline-block;margin-top:4px;font-size:12px;text-decoration:underline;opacity:.75';
        box.appendChild(h); box.appendChild(p); box.appendChild(a);
        if(anchor) host.insertBefore(box, anchor); else host.parentElement.insertBefore(box, host.nextSibling);
      }
    }
    // Delivery line (placeholder; hidden while DELIVERY_TEXT is empty)
    var g = document.getElementById('vr-guarantee');
    if(g && !document.getElementById('vr-delivery')){
      var dl=document.createElement('div'); dl.id='vr-delivery'; dl.dir='rtl';
      var s=document.createElement('span'); s.textContent=CFG.DELIVERY_TEXT; dl.appendChild(s);
      if(!CFG.DELIVERY_TEXT) dl.hidden=true;
      g.parentElement.insertBefore(dl, g.nextSibling);
    }
  }

  function cart(){
    each('main a, main span, main h3, main h4', function(el){
      if(/^\/products\//.test(el.getAttribute && el.getAttribute('href')||'')) add(el,'vr-cart-item-title');
    });
    each('main button, main a', function(b){
      if(/إتمام\s*الطلب|إتمام\s*الشراء|الدفع|Checkout/i.test(txt(b))) add(b,'vr-checkout');
    });
    each('main span, main div, main strong', function(el){
      if(el.children.length===0 && /(ر\.س|SAR)/.test(txt(el)) && /الإجمالي|المجموع/.test(txt(el.parentElement||el))) add(el,'vr-cart-total');
    });
    // Purple badges/pills in cart
    each('main span, main div', function(el){ if(el.children.length===0 && txt(el).length<20 && isPurple(el)) hide(el); });
  }

  var t=null;
  function apply(){ try{ ensureFonts(); if(isPDP) pdp(); else cart(); }catch(e){ /* never break the page */ } }
  function schedule(){ clearTimeout(t); t=setTimeout(apply,120); }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',apply); else apply();
  window.addEventListener('load',apply);
  // Zid renders some widgets late (Tabby/Tamara, cart lines): re-apply, debounced, for 20s
  var mo = new MutationObserver(schedule);
  mo.observe(document.documentElement,{childList:true,subtree:true});
  setTimeout(function(){ mo.disconnect(); },20000);
})();

}catch(e){}
/* -- chrome: header/footer/collection/pages/404 -- */
try{(function(){if(document.getElementById("vr-chrome-css"))return;var s=document.createElement('style');s.id="vr-chrome-css";s.textContent="/* V\u00c9RIT\u00c9 \u2014 chrome layer: header \u00b7 footer \u00b7 collection \u00b7 static pages \u00b7 404\n   Scope: everything lives under html.vr-chrome (added by chrome.js before paint).\n   Identity: black #0B0B0B \u00b7 ivory #EFE9DF \u00b7 amber #B8894A \u00b7 Amiri (AR) + Cormorant Garamond (Latin).\n   Banned words never appear in this file. */\n\nhtml.vr-chrome{\n  --vr-ink:#0B0B0B; --vr-ivory:#EFE9DF; --vr-paper:#F7F3EC; --vr-amber:#B8894A;\n  --vr-mute:#8A8378; --vr-line:rgba(11,11,11,.12);\n  --vr-ar:'Amiri',serif; --vr-lat:'Cormorant Garamond',serif;\n}\n\n/* ---------- 1. HEADER ---------- */\nhtml.vr-chrome header,\nhtml.vr-chrome .header,\nhtml.vr-chrome #header{\n  background:var(--vr-paper)!important; border-bottom:1px solid var(--vr-line)!important;\n  box-shadow:none!important;\n}\n/* quiet the shop clutter: duplicate category links, login text, language badge */\nhtml.vr-chrome [data-vr-hide]{display:none!important}\nhtml.vr-chrome header a, html.vr-chrome header button{\n  font-family:var(--vr-ar)!important; color:var(--vr-ink)!important;\n  font-size:15px!important; letter-spacing:.02em; text-transform:none;\n}\nhtml.vr-chrome .vr-wordmark{\n  font-family:var(--vr-lat); font-weight:500; font-size:26px; letter-spacing:.42em;\n  color:var(--vr-ink); text-decoration:none; direction:ltr; display:inline-block;\n  margin-inline-end:-.42em; /* optical centre after letter-spacing */\n}\nhtml.vr-chrome .vr-logo-swapped img{display:none!important}\nhtml.vr-chrome .vr-nav{display:flex; gap:34px; justify-content:center; align-items:center;\n  font-family:var(--vr-ar); font-size:15px}\nhtml.vr-chrome .vr-nav a{color:var(--vr-ink)!important; text-decoration:none; position:relative; padding:6px 0}\nhtml.vr-chrome .vr-nav a::after{content:\"\"; position:absolute; inset-inline:0; bottom:0; height:1px;\n  background:var(--vr-amber); transform:scaleX(0); transition:transform .5s cubic-bezier(.2,.7,.2,1)}\nhtml.vr-chrome .vr-nav a:hover::after{transform:scaleX(1)}\n\n/* top announcement bar: one calm line */\nhtml.vr-chrome .vr-annc{background:var(--vr-ink)!important; color:var(--vr-ivory)!important;\n  font-family:var(--vr-ar)!important; font-size:13px!important; letter-spacing:.03em;\n  text-align:center; padding:9px 16px!important; animation:none!important}\nhtml.vr-chrome .vr-annc *{animation:none!important; color:inherit!important}\n\n/* ---------- 2. FOOTER ---------- */\nhtml.vr-chrome .vr-zid-footer-hidden{display:none!important}\nhtml.vr-chrome .vr-footer{background:var(--vr-ink); color:var(--vr-ivory); padding:88px 24px 36px;\n  font-family:var(--vr-ar); direction:rtl}\nhtml.vr-chrome .vr-footer .vr-f-inner{max-width:1120px; margin:0 auto}\nhtml.vr-chrome .vr-footer .vr-f-mark{font-family:var(--vr-lat); font-size:34px; letter-spacing:.5em;\n  text-align:center; direction:ltr; margin:0 -.5em 14px 0}\nhtml.vr-chrome .vr-footer .vr-f-line{width:64px; height:1px; background:var(--vr-amber); margin:0 auto 18px}\nhtml.vr-chrome .vr-footer .vr-f-tag{text-align:center; color:#CFC7B9; font-size:16px; margin-bottom:64px}\nhtml.vr-chrome .vr-footer .vr-f-cols{display:grid; grid-template-columns:repeat(3,1fr); gap:40px;\n  border-top:1px solid rgba(239,233,223,.14); padding-top:40px}\nhtml.vr-chrome .vr-footer h4{font-family:var(--vr-ar); font-weight:400; font-size:13px; letter-spacing:.08em;\n  color:var(--vr-amber); margin:0 0 16px}\nhtml.vr-chrome .vr-footer a{color:var(--vr-ivory)!important; text-decoration:none; opacity:.86;\n  display:block; padding:5px 0; font-size:15px; transition:opacity .3s}\nhtml.vr-chrome .vr-footer a:hover{opacity:1}\nhtml.vr-chrome .vr-footer .vr-social{display:flex; gap:18px; margin-top:4px}\nhtml.vr-chrome .vr-footer .vr-social a{display:inline-flex; width:22px; height:22px; padding:0; opacity:.8}\nhtml.vr-chrome .vr-footer .vr-social svg{width:22px; height:22px; stroke:currentColor; fill:none; stroke-width:1.2}\nhtml.vr-chrome .vr-footer .vr-f-legal{margin-top:56px; padding-top:22px; border-top:1px solid rgba(239,233,223,.10);\n  display:flex; justify-content:space-between; gap:16px; flex-wrap:wrap; font-size:12px; color:#9E968A}\nhtml.vr-chrome .vr-footer .vr-pay{filter:grayscale(1) brightness(1.6); opacity:.55; max-height:22px}\nhtml.vr-chrome .vr-footer .vr-pay-row{display:flex; gap:14px; align-items:center; flex-wrap:wrap}\n\n/* ---------- 3. COLLECTION ---------- */\nhtml.vr-chrome.vr-page-collection main,\nhtml.vr-chrome.vr-page-collection .vr-main{background:var(--vr-paper)}\nhtml.vr-chrome.vr-page-collection h1{font-family:var(--vr-ar)!important; font-weight:400!important;\n  font-size:34px!important; text-align:center; margin:64px 0 8px!important; color:var(--vr-ink)!important}\nhtml.vr-chrome .vr-coll-sub{font-family:var(--vr-ar); text-align:center; color:var(--vr-mute); margin:0 0 56px; font-size:16px}\nhtml.vr-chrome.vr-page-collection .vr-card{background:transparent!important; border:0!important; box-shadow:none!important;\n  text-align:center}\nhtml.vr-chrome.vr-page-collection .vr-card img{background:#EDE6DA; aspect-ratio:4/5; object-fit:cover;\n  transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}\nhtml.vr-chrome.vr-page-collection .vr-card:hover img{transform:scale(1.025)}\nhtml.vr-chrome.vr-page-collection .vr-card-name{font-family:var(--vr-lat)!important; letter-spacing:.32em;\n  font-size:17px!important; margin-top:18px!important; color:var(--vr-ink)!important; direction:ltr}\nhtml.vr-chrome.vr-page-collection .vr-card-price{font-family:var(--vr-ar)!important; color:var(--vr-mute)!important;\n  font-size:14px!important}\n/* hide shop noise on cards: badges, ratings, quick-add, share, SKU */\nhtml.vr-chrome .vr-card [class*=\"badge\"], html.vr-chrome .vr-card [class*=\"label\"],\nhtml.vr-chrome .vr-card [class*=\"rating\"], html.vr-chrome .vr-card [class*=\"discount\"],\nhtml.vr-chrome .vr-card [class*=\"wishlist\"], html.vr-chrome .vr-card [class*=\"share\"],\nhtml.vr-chrome [class*=\"sku\"], html.vr-chrome .vr-noise{display:none!important}\nhtml.vr-chrome.vr-page-collection .vr-grid{display:grid!important; grid-template-columns:repeat(3,1fr)!important;\n  gap:56px 40px!important; max-width:1120px; margin:0 auto!important; padding:0 24px 96px}\n\n/* ---------- 4. STATIC PAGES ---------- */\nhtml.vr-chrome.vr-page-static .vr-prose{max-width:720px; margin:0 auto; padding:72px 24px 104px;\n  font-family:var(--vr-ar); color:var(--vr-ink); font-size:17px; line-height:2}\nhtml.vr-chrome.vr-page-static .vr-prose h1{font-family:var(--vr-ar)!important; font-weight:400!important;\n  font-size:36px!important; text-align:center; margin:0 0 12px!important}\nhtml.vr-chrome.vr-page-static .vr-prose h1::after{content:\"\"; display:block; width:56px; height:1px;\n  background:var(--vr-amber); margin:22px auto 48px}\nhtml.vr-chrome.vr-page-static .vr-prose h2, html.vr-chrome.vr-page-static .vr-prose h3,\nhtml.vr-chrome.vr-page-static .vr-prose h4{font-family:var(--vr-ar)!important; font-weight:700!important;\n  font-size:19px!important; margin:40px 0 8px!important; color:var(--vr-ink)!important}\nhtml.vr-chrome.vr-page-static .vr-prose p, html.vr-chrome.vr-page-static .vr-prose li{color:#2B2824}\nhtml.vr-chrome.vr-page-static .vr-prose a{color:var(--vr-ink)!important; text-decoration:underline;\n  text-decoration-color:var(--vr-amber); text-underline-offset:4px}\nhtml.vr-chrome.vr-page-static [class*=\"breadcrumb\"]{display:none!important}\n\n/* ---------- 5. 404 ---------- */\nhtml.vr-chrome .vr-404{min-height:70vh; display:flex; flex-direction:column; align-items:center; justify-content:center;\n  background:var(--vr-ink); color:var(--vr-ivory); text-align:center; padding:80px 24px; font-family:var(--vr-ar)}\nhtml.vr-chrome .vr-404 .vr-404-mark{font-family:var(--vr-lat); letter-spacing:.5em; font-size:28px; direction:ltr; margin-inline-end:-.5em}\nhtml.vr-chrome .vr-404 p{font-size:20px; margin:28px 0 36px; color:#D8D0C2}\nhtml.vr-chrome .vr-404 a{color:var(--vr-ivory)!important; border:1px solid rgba(239,233,223,.4); padding:12px 34px;\n  text-decoration:none; font-size:15px; transition:background .4s}\nhtml.vr-chrome .vr-404 a:hover{background:rgba(239,233,223,.08)}\n\n/* ---------- 6. MOBILE ---------- */\n@media (max-width:760px){\n  html.vr-chrome .vr-nav{gap:20px; font-size:14px; overflow-x:auto; justify-content:flex-start; padding:0 16px;\n    scrollbar-width:none}\n  html.vr-chrome .vr-wordmark{font-size:20px}\n  html.vr-chrome .vr-footer{padding:64px 20px 28px}\n  html.vr-chrome .vr-footer .vr-f-cols{grid-template-columns:1fr; gap:30px; text-align:center}\n  html.vr-chrome .vr-footer .vr-social{justify-content:center}\n  html.vr-chrome .vr-footer .vr-f-legal{flex-direction:column; align-items:center; text-align:center}\n  html.vr-chrome.vr-page-collection .vr-grid{grid-template-columns:repeat(2,1fr)!important; gap:36px 16px!important; padding:0 16px 72px}\n  html.vr-chrome.vr-page-collection h1{font-size:28px!important; margin-top:44px!important}\n  html.vr-chrome.vr-page-static .vr-prose{padding:48px 20px 80px; font-size:16px}\n}\n@media (prefers-reduced-motion:reduce){ html.vr-chrome *{transition:none!important; animation:none!important} }\n/* grid safety: never let intrinsic image widths overflow the column */\nhtml.vr-chrome.vr-page-collection .vr-grid > *{min-width:0!important; width:auto!important; max-width:100%!important}\nhtml.vr-chrome.vr-page-collection .vr-card img{width:100%!important; height:auto!important; display:block}\n";(document.head||document.documentElement).appendChild(s);})();}catch(e){}
try{
/* VÉRITÉ — chrome layer (header · footer · collection · static · 404)
   Standalone, idempotent, defensive: if a target is not found it does nothing.
   Owner of the save: the main site agent. This file never touches the product page body,
   the cart, checkout, the pixel, or Tabby/Tamara widgets. */
(function () {
  'use strict';
  if (window.__vrChrome) return; window.__vrChrome = true;

  /* ---- CONFIG (edit here only) ---- */
  var VR = {
    email: 'retail@calaverite.sa',                 // PENDING: Vérité address on calaverite.sa not confirmed. Empty = email line hidden. Candidate: retail@calaverite.sa
    keepExistingPhone: true,   // pending decision — phone kept exactly as Zid shows it
    social: [                  // verified: TikTok + Instagram via Buffer; Snapchat from the live store. X not verified -> omitted
      { k: 'tiktok',    url: 'https://www.tiktok.com/@verite.sa', label: 'TikTok' },
      { k: 'instagram', url: 'https://www.instagram.com/verite_sa', label: 'Instagram' },
      { k: 'snapchat',  url: 'https://www.snapchat.com/add/verite.sa', label: 'Snapchat' }
    ],
    nav: [
      { t: 'الدار',          h: '/' },
      { t: 'العطور',         h: '/categories/1651917/عطور-للجنسين' },
      { t: 'الضمان الذهبي',  h: '/pages/refund-exchange-policy' },
      { t: 'الشحن والدفع',   h: '/shipping-and-payment' }
    ],
    title: 'فيريت | دار عطور خاصة'
  };
  var BANNED = [/عطور\s*فاخرة/g, /لا\s*يُ?نسى/g, /يترك\s*أثرا?ً?/g, /بريميوم/g, /فاخر[ةه]?/g];

  var d = document, H = d.documentElement, path = decodeURIComponent(window.__VR_PATH || location.pathname); /* __VR_PATH: local test hook only */
  H.classList.add('vr-chrome');

  var isCollection = /^\/categories\//.test(path) || /^\/products\/?$/.test(path);
  var isStatic = /^\/pages\//.test(path) || /^\/shipping-and-payment/.test(path);
  if (isCollection) H.classList.add('vr-page-collection');
  if (isStatic) H.classList.add('vr-page-static');

  function txt(el) { return (el && el.textContent || '').replace(/\s+/g, ' ').trim(); }
  function $$(s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); }

  /* ---- title + banned phrases (chrome scopes only) ---- */
  function scrub(root) {
    if (!root) return;
    var w = d.createTreeWalker(root, NodeFilter.SHOW_TEXT, null), n;
    while ((n = w.nextNode())) {
      var v = n.nodeValue, o = v;
      if (/عطور\s*فاخرة/.test(v)) v = v.replace(/عطور\s*فاخرة/g, 'دار عطور خاصة');
      BANNED.forEach(function (re) { v = v.replace(re, ''); });
      if (v !== o) n.nodeValue = v.replace(/\s{2,}/g, ' ');
    }
  }
  function fixTitle() {
    if (/عطور\s*فاخرة/.test(d.title)) d.title = d.title.replace(/فيريت\s*\|\s*عطور\s*فاخرة/, VR.title).replace(/عطور\s*فاخرة/, 'دار عطور خاصة');
  }

  /* ---- HEADER ---- */
  function header() {
    var hd = d.querySelector('header') || d.querySelector('.header, #header');
    if (!hd || hd.dataset.vrDone) return; hd.dataset.vrDone = '1';
    // logo -> wordmark
    var logoA = $$('a', hd).filter(function (a) {
      var h = a.getAttribute('href') || ''; return a.querySelector('img') && (h === '/' || /verite-sa\.com\/?$/.test(h));
    })[0];
    if (logoA) {
      logoA.classList.add('vr-logo-swapped');
      var wm = d.createElement('span'); wm.className = 'vr-wordmark'; wm.textContent = 'VÉRITÉ';
      logoA.appendChild(wm); logoA.setAttribute('aria-label', 'VÉRITÉ');
    }
    // hide clutter links (keep search, account icon, cart)
    var hideTexts = ['الأكثر مبيعاً', 'الأكثر مبيعا', 'تسجيل الدخول', 'تسجيل الخروج', 'AR', 'LA PREMIÈRE COLLECTION'];
    var seenAll = false;
    $$('a, li', hd).forEach(function (el) {
      var t = txt(el); if (el.querySelector && el.querySelector('img,svg') && t.length < 2) return;
      if (hideTexts.indexOf(t) > -1) { (el.closest('li') || el).setAttribute('data-vr-hide', ''); return; }
      if (t === 'جميع المنتجات' || t === 'الصفحة الرئيسية') { (el.closest('li') || el).setAttribute('data-vr-hide', ''); if (t === 'جميع المنتجات') seenAll = true; }
    });
    // quiet nav
    if (!d.querySelector('.vr-nav')) {
      var nav = d.createElement('nav'); nav.className = 'vr-nav'; nav.setAttribute('aria-label', 'التنقل');
      VR.nav.forEach(function (i) { var a = d.createElement('a'); a.href = i.h; a.textContent = i.t; nav.appendChild(a); });
      hd.appendChild(nav);
    }
    scrub(hd);
  }

  /* ---- announcement bar: one calm line ---- */
  function annc() {
    var cands = $$('body *').filter(function (el) {
      return el.children.length < 6 && /ضمان\s*VÉRITÉ\s*الذهبي/.test(txt(el)) && el.getBoundingClientRect().top < 140;
    });
    var bar = cands.sort(function (a, b) { return txt(a).length - txt(b).length; })[0];
    if (bar && !bar.dataset.vrDone) {
      bar.dataset.vrDone = '1'; bar.classList.add('vr-annc');
      bar.textContent = 'الضمان الذهبي — عيّنة مع كل طلب لتجرّب العطر قبل فتح الزجاجة';
    }
  }

  /* ---- FOOTER ---- */
  var ICONS = {
    tiktok: '<svg viewBox="0 0 24 24"><path d="M14 3v11.2a3.3 3.3 0 1 1-3.3-3.3"/><path d="M14 3c.4 2.6 2.2 4.4 5 4.6"/></svg>',
    instagram: '<svg viewBox="0 0 24 24"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".6"/></svg>',
    snapchat: '<svg viewBox="0 0 24 24"><path d="M12 3.5c3 0 5 2.2 5 5v2.3l1.8.6-1.6 1.6c.6 1.7 1.9 2.8 3.3 3.2-1 .9-2.4.8-3 .8l-.6 1.6c-1.4-.4-3 .3-4.9 1.9-1.9-1.6-3.5-2.3-4.9-1.9l-.6-1.6c-.6 0-2 .1-3-.8 1.4-.4 2.7-1.5 3.3-3.2L5.2 11.4 7 10.8V8.5c0-2.8 2-5 5-5z"/></svg>'
  };
  function footer() {
    var zf = d.querySelector('footer') || d.querySelector('.footer, #footer');
    if (!zf || zf.dataset.vrDone) return; zf.dataset.vrDone = '1';
    var tel = zf.querySelector('a[href^="tel:"]');
    var cr = (txt(zf).match(/(?:السجل التجاري|سجل تجاري|CR)[^\d]{0,12}(\d{10})/) || [])[1];
    var pays = $$('img', zf).filter(function (i) { return /pay|visa|master|mada|tabby|tamara|smsa|aramex|dhl/i.test((i.alt || '') + (i.src || '')); });

    var f = d.createElement('footer'); f.className = 'vr-footer'; f.setAttribute('dir', 'rtl');
    var soc = VR.social.map(function (s) {
      return '<a href="' + s.url + '" target="_blank" rel="noopener" aria-label="' + s.label + '">' + ICONS[s.k] + '</a>';
    }).join('');
    var contact = '';
    if (VR.email) contact += '<a href="mailto:' + VR.email + '">' + VR.email + '</a>';
    if (VR.keepExistingPhone && tel) contact += '<a href="' + tel.getAttribute('href') + '" dir="ltr">' + txt(tel) + '</a>';
    f.innerHTML =
      '<div class="vr-f-inner">' +
        '<div class="vr-f-mark">VÉRITÉ</div><div class="vr-f-line"></div>' +
        '<div class="vr-f-tag">دار عطور خاصة</div>' +
        '<div class="vr-f-cols">' +
          '<div><h4>الدار</h4><a href="/categories/1651917/عطور-للجنسين">العطور</a><a href="/pages/refund-exchange-policy">الضمان الذهبي والإرجاع</a><a href="/shipping-and-payment">الشحن والدفع</a></div>' +
          '<div><h4>الأحكام</h4><a href="/pages/terms-and-conditions">الشروط والأحكام</a><a href="/pages/license">الترخيص</a><a href="/pages/refund-exchange-policy">سياسة الاستبدال والإرجاع</a></div>' +
          '<div><h4>تواصل</h4>' + contact + '<div class="vr-social">' + soc + '</div></div>' +
        '</div>' +
        '<div class="vr-f-legal"><span><svg class="ic ic-copy" viewBox="0 0 16 16" role="img" aria-label="حقوق النشر" focusable="false" style="display:inline-block;width:.82em;height:.82em;vertical-align:-.06em;overflow:visible;flex:none"><g fill="none" stroke="currentColor" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round" vector-effect="non-scaling-stroke"><circle cx="8" cy="8" r="6.25"/><path d="M10.1 6.1a2.75 2.75 0 1 0 0 3.8"/></g></svg> ' + new Date().getFullYear() + ' VÉRITÉ' + (cr ? ' · السجل التجاري ' + cr : '') + '</span><span class="vr-pay-row"></span></div>' +
      '</div>';
    var row = f.querySelector('.vr-pay-row');
    pays.slice(0, 9).forEach(function (i) { var c = i.cloneNode(true); c.className = 'vr-pay'; c.removeAttribute('style'); row.appendChild(c); });
    zf.parentNode.insertBefore(f, zf.nextSibling);
    zf.classList.add('vr-zid-footer-hidden');
    // keep any Zid-injected forms (e.g. back-in-stock) out of view on in-stock pages: handled by main agent
  }

  /* ---- COLLECTION ---- */
  function collection() {
    if (!isCollection) return;
    var h1 = d.querySelector('main h1, h1');
    if (h1 && !h1.dataset.vrDone) {
      h1.dataset.vrDone = '1'; h1.textContent = 'العطور';
      var sub = d.createElement('p'); sub.className = 'vr-coll-sub'; sub.textContent = 'تُصنع بعناية، وتُقدَّم بهدوء.';
      h1.insertAdjacentElement('afterend', sub);
    }
    var cards = [];
    $$('a[href*="/products/"]').forEach(function (a) {
      if (!a.querySelector('img')) return;
      var c = a, i = 0;
      while (c.parentElement && i < 4 && !/ر\.س|SAR/.test(txt(c))) { c = c.parentElement; i++; }
      if (cards.indexOf(c) < 0 && /ر\.س|SAR/.test(txt(c))) cards.push(c);
    });
    cards.forEach(function (c) {
      if (c.dataset.vrDone) return; c.dataset.vrDone = '1'; c.classList.add('vr-card');
      $$('h2,h3,h4,.product-title,[class*="title"],[class*="name"]', c).slice(0, 1).forEach(function (n) {
        n.classList.add('vr-card-name');
        n.textContent = txt(n).replace(/^\s*0?\d{1,2}\s*[·\-–]?\s*/, '').replace(/\s*[·\-–]?\s*0?\d{1,2}\s*$/, '');
      });
      $$('*', c).filter(function (n) { return !n.children.length && /ر\.س|SAR/.test(txt(n)); }).slice(0, 1)
        .forEach(function (n) { n.classList.add('vr-card-price'); });
    });
    if (cards.length > 1) {
      var p = cards[0].parentElement;
      if (cards.every(function (c) { return c.parentElement === p; })) p.classList.add('vr-grid');
    }
    scrub(d.querySelector('main') || d.body);
  }

  /* ---- STATIC PAGES ---- */
  function staticPage() {
    if (!isStatic) return;
    var h1 = d.querySelector('main h1, h1'); if (!h1) return;
    var box = h1.parentElement;
    while (box && box.parentElement && box.children.length < 3) box = box.parentElement;
    if (box && !box.dataset.vrDone) { box.dataset.vrDone = '1'; box.classList.add('vr-prose'); scrub(box); }
  }

  /* ---- 404 ---- */
  function notFound() {
    var t = (d.title + ' ' + txt(d.querySelector('main') || d.body).slice(0, 400));
    if (!/404|الصفحة غير موجودة|غير موجودة/.test(t) || d.querySelector('.vr-404')) return;
    var m = d.querySelector('main'); if (!m) return;
    m.innerHTML = '<section class="vr-404"><div class="vr-404-mark">VÉRITÉ</div>' +
      '<p>الصفحة التي تبحث عنها لم تعد هنا.</p><a href="/categories/1651917/عطور-للجنسين">عُد إلى العطور</a></section>';
  }

  function run() {
    try { fixTitle(); } catch (e) {}
    [header, annc, footer, collection, staticPage, notFound].forEach(function (fn) { try { fn(); } catch (e) { /* stay silent, never break the store */ } });
  }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', run); else run();
  // Zid re-renders parts after load; re-apply briefly, then stop observing
  var mo = new MutationObserver(function () { run(); });
  mo.observe(d.documentElement, { childList: true, subtree: true });
  setTimeout(function () { mo.disconnect(); }, 4000);
})();

}catch(e){}
/* -- homepage v19 -- */
try{(function(){if(document.getElementById("vr-home-css"))return;var s=document.createElement('style');s.id="vr-home-css";s.textContent="/* V\u00c9RIT\u00c9 \u2014 Homepage v19 (scoped: #vr-home + html.vr-h19 only) */\nhtml.vr-h19 #vr-home{\n  --vr-black:#0b0b0b; --vr-ink:#141312; --vr-ivory:#efe9df; --vr-ivory-dim:rgba(239,233,223,.62);\n  --vr-amber:#c9a46a; --vr-line:rgba(239,233,223,.14);\n  --vr-serif-lat:'Cormorant Garamond',Georgia,serif; --vr-serif-ar:'Amiri','Times New Roman',serif;\n  background:var(--vr-black); color:var(--vr-ivory); direction:rtl;\n  font-family:var(--vr-serif-ar); -webkit-font-smoothing:antialiased; overflow:hidden;\n}\nhtml.vr-h19 #vr-home *{box-sizing:border-box;margin:0;padding:0}\nhtml.vr-h19 #vr-home a{color:inherit;text-decoration:none}\nhtml.vr-h19 #vr-home .vr-lat{font-family:var(--vr-serif-lat);direction:ltr;unicode-bidi:isolate}\n\n/* Hero */\nhtml.vr-h19 #vr-home .vr-hero{position:relative;height:min(92vh,980px);min-height:560px;display:flex;align-items:flex-end;justify-content:center;isolation:isolate;overflow:hidden;background:#0b0b0b}\nhtml.vr-h19 #vr-home .vr-hero-media{position:absolute;inset:-2px;z-index:-2;background-size:cover;background-position:center 30%;filter:brightness(.62) contrast(1.08) saturate(.85);transform:scale(1.06);transition:transform 14s cubic-bezier(.2,.6,.2,1)}\nhtml.vr-h19 #vr-home.vr-ready .vr-hero-media{transform:scale(1)}\nhtml.vr-h19 #vr-home .vr-hero::after{content:\"\";position:absolute;inset:0;z-index:-1;background:radial-gradient(90% 60% at 50% 78%,rgba(11,11,11,.85) 0%,rgba(11,11,11,.35) 60%,rgba(11,11,11,0) 100%),linear-gradient(180deg,rgba(11,11,11,.35) 0%,rgba(11,11,11,.45) 50%,rgba(11,11,11,.97) 100%)}\nhtml.vr-h19 #vr-home .vr-hero-copy{text-align:center;padding:0 24px 12vh}\nhtml.vr-h19 #vr-home .vr-wordmark{font-family:var(--vr-serif-lat);font-weight:300;font-size:clamp(44px,8vw,112px);letter-spacing:.32em;margin-inline-start:.32em;line-height:1}\nhtml.vr-h19 #vr-home .vr-tag{margin-top:22px;font-size:clamp(17px,2vw,22px);color:var(--vr-ivory-dim)}\nhtml.vr-h19 #vr-home .vr-cta{display:inline-block;margin-top:40px;padding:14px 34px;border:1px solid rgba(239,233,223,.55);font-size:16px;letter-spacing:.02em;transition:background .6s,color .6s,border-color .6s}\nhtml.vr-h19 #vr-home .vr-cta:hover{background:var(--vr-ivory);color:var(--vr-black);border-color:var(--vr-ivory)}\n\n/* Statement */\nhtml.vr-h19 #vr-home .vr-statement{max-width:760px;margin:0 auto;padding:clamp(96px,14vw,180px) 24px clamp(72px,10vw,140px);text-align:center}\nhtml.vr-h19 #vr-home .vr-eyebrow{font-family:var(--vr-serif-lat);font-size:13px;letter-spacing:.42em;color:var(--vr-amber);text-transform:uppercase}\nhtml.vr-h19 #vr-home .vr-statement h2{margin-top:26px;font-weight:400;font-size:clamp(26px,3.4vw,40px);line-height:1.6}\nhtml.vr-h19 #vr-home .vr-rule{width:56px;height:1px;background:var(--vr-amber);margin:34px auto 0;opacity:.7}\n\n/* Collection */\nhtml.vr-h19 #vr-home .vr-collection{max-width:1320px;margin:0 auto;padding:0 clamp(20px,4vw,56px) clamp(96px,12vw,160px)}\nhtml.vr-h19 #vr-home .vr-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(20px,3vw,44px)}\nhtml.vr-h19 #vr-home .vr-card--feature{grid-column:1/-1}\nhtml.vr-h19 #vr-home .vr-card{display:block;position:relative}\nhtml.vr-h19 #vr-home .vr-card-media{position:relative;aspect-ratio:4/5;background:var(--vr-ink);overflow:hidden}\nhtml.vr-h19 #vr-home .vr-card--feature .vr-card-media{aspect-ratio:16/9}\nhtml.vr-h19 #vr-home .vr-card-media img{width:100%;height:100%;object-fit:cover;transition:transform 2.4s cubic-bezier(.2,.6,.2,1),opacity 1.2s}\nhtml.vr-h19 #vr-home .vr-card:hover .vr-card-media img{transform:scale(1.035)}\nhtml.vr-h19 #vr-home .vr-card-media .vr-ph{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:var(--vr-serif-lat);letter-spacing:.3em;font-size:22px;color:rgba(239,233,223,.35);background:radial-gradient(120% 90% at 50% 40%,#1b1916 0%,#0b0b0b 70%)}\nhtml.vr-h19 #vr-home .vr-card-meta{display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:20px 2px 0;border-top:1px solid transparent}\nhtml.vr-h19 #vr-home .vr-name{font-family:var(--vr-serif-lat);font-weight:400;font-size:clamp(20px,2vw,26px);letter-spacing:.24em}\nhtml.vr-h19 #vr-home .vr-name-ar{display:block;font-family:var(--vr-serif-ar);font-size:15px;letter-spacing:0;color:var(--vr-ivory-dim);margin-top:6px}\nhtml.vr-h19 #vr-home .vr-price{font-size:15px;color:var(--vr-ivory-dim);white-space:nowrap}\nhtml.vr-h19 #vr-home .vr-discover{font-size:14px;color:var(--vr-amber);opacity:0;transform:translateY(4px);transition:opacity .8s,transform .8s}\nhtml.vr-h19 #vr-home .vr-card:hover .vr-discover{opacity:1;transform:none}\n\n/* Guarantee */\nhtml.vr-h19 #vr-home .vr-guarantee{border-top:1px solid var(--vr-line);border-bottom:1px solid var(--vr-line)}\nhtml.vr-h19 #vr-home .vr-guarantee-in{max-width:1100px;margin:0 auto;padding:clamp(56px,7vw,88px) 24px;display:grid;grid-template-columns:repeat(3,1fr);gap:40px;text-align:center}\nhtml.vr-h19 #vr-home .vr-g-title{font-size:20px}\nhtml.vr-h19 #vr-home .vr-g-text{margin-top:10px;font-size:15px;line-height:1.9;color:var(--vr-ivory-dim)}\nhtml.vr-h19 #vr-home .vr-g-text a{border-bottom:1px solid rgba(201,164,106,.5)}\n\n/* Closing */\nhtml.vr-h19 #vr-home .vr-closing{padding:clamp(96px,12vw,160px) 24px;text-align:center}\nhtml.vr-h19 #vr-home .vr-closing .vr-wordmark{font-size:clamp(30px,4vw,52px)}\nhtml.vr-h19 #vr-home .vr-closing p{margin-top:18px;color:var(--vr-ivory-dim);font-size:16px}\n\n/* Reveal motion */\nhtml.vr-h19 #vr-home [data-vr-reveal]{opacity:0;transform:translateY(18px);transition:opacity 1.4s cubic-bezier(.2,.6,.2,1),transform 1.4s cubic-bezier(.2,.6,.2,1)}\nhtml.vr-h19 #vr-home [data-vr-reveal].vr-in{opacity:1;transform:none}\n@media (prefers-reduced-motion:reduce){\n  html.vr-h19 #vr-home [data-vr-reveal]{opacity:1;transform:none;transition:none}\n  html.vr-h19 #vr-home .vr-hero-media{transform:none;transition:none}\n}\n\n/* Mobile */\n@media (max-width:720px){\n  html.vr-h19 #vr-home .vr-hero{height:86vh;min-height:520px}\n  html.vr-h19 #vr-home .vr-wordmark{letter-spacing:.22em;margin-inline-start:.22em}\n  html.vr-h19 #vr-home .vr-grid{grid-template-columns:1fr}\n  html.vr-h19 #vr-home .vr-card--feature .vr-card-media{aspect-ratio:4/5}\n  html.vr-h19 #vr-home .vr-discover{opacity:1;transform:none}\n  html.vr-h19 #vr-home .vr-guarantee-in{grid-template-columns:1fr;gap:34px}\n}\n\n/* Hide native homepage content + legacy V18 homepage layer, only while v19 is active on the homepage */\nhtml.vr-h19 main,\nhtml.vr-h19 [data-vr-legacy-home]{display:none !important}\n";(document.head||document.documentElement).appendChild(s);})();}catch(e){}
try{
/* VÉRITÉ — Homepage v19 module.
   Scope: homepage only. Reads product links/images/prices from Zid's own product cards (never invents prices),
   renders #vr-home, then hides native <main> and any element marked/selected as the legacy V18 homepage.
   Does not touch ttq / the TikTok pixel, cart, header or footer. */
(function () {
  'use strict';
  if (window.__VR_HOME_V19__) return; window.__VR_HOME_V19__ = true;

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

  function harvest() {
    var out = {};
    var anchors = document.querySelectorAll('a[href*="/products/"]');
    for (var i = 0; i < anchors.length; i++) {
      var a = anchors[i];
      var hay = norm((a.getAttribute('title') || '') + ' ' + a.textContent + ' ' + a.getAttribute('href'));
      for (var j = 0; j < PRODUCTS.length; j++) {
        var p = PRODUCTS[j];
        if (out[p.key] && out[p.key].img) continue;
        var hit = p.match.some(function (m) { return hay.indexOf(norm(m)) !== -1; });
        if (!hit) continue;
        // skip bundles / gift boxes / vouchers
        if (/gift|box|bundle|voucher|بطاقة|هدية|صندوق|مجموعة كاملة/.test(hay)) continue;
        var card = a, img = null, price = '';
        var own = a.getAttribute('href');
        for (var k = 0; k < 5 && card; k++) {
          // stop climbing once the container holds another product's link (prevents borrowing a neighbour's image/price)
          if (k > 0 && card.querySelectorAll) {
            var others = Array.prototype.some.call(card.querySelectorAll('a[href*="/products/"]'), function (x) { return x.getAttribute('href') !== own; });
            if (others) break;
          }
          img = img || card.querySelector && card.querySelector('img');
          if (!price && card.textContent) {
            var m = card.textContent.match(/([\d٠-٩][\d٠-٩,.]*)\s*(ر\.س|SAR)/);
            if (m) price = m[0];
          }
          if (img && price) break;
          card = card.parentElement;
        }
        var src = img ? (img.currentSrc || img.getAttribute('src') || img.getAttribute('data-src') || '') : '';
        out[p.key] = { href: a.getAttribute('href'), img: src, price: price };
      }
    }
    return out;
  }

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
  // Zid renders some product grids late; retry harvest once if nothing was found.
  setTimeout(function () {
    var r = document.getElementById('vr-home');
    if (r && !r.querySelector('.vr-card-media img')) { r.parentNode.removeChild(r); mount(); }
  }, 1500);
})();

}catch(e){}
/* -- homepage safety net -- */
try{(function(){var p=location.pathname.replace(/\/+$/,'');if(!(p===''||p==='/ar'||p==='/en'))return;
function ok(){return !!document.getElementById('vr-home')&&!!document.querySelector('#vr-home .vr-card');}
function heal(){if(ok())return;try{window.__VR_HOME_V19__=false;}catch(e){}
  /* never leave the homepage blank: fall back to V18 */
  document.documentElement.classList.remove('vr-h19','vr-is-home');
  document.querySelectorAll('[data-vr-legacy-home]').forEach(function(n){n.removeAttribute('data-vr-legacy-home');});
  var r=document.getElementById('vr-home'); if(r&&r.parentNode) r.parentNode.removeChild(r);}
setTimeout(heal,3500);})();}catch(e){}
/* ==== END VERITE SITE v19 ==== */
