
/* ==== VERITE SITE v19c-legal BEGIN (legal+bilingual) 2026-12-07 ==== */

/* ---- v19c legal + bilingual (approved legal doc 7 Dec 2026) ---- */
(function(){
  'use strict';
  if (window.__VR_V19C_LEGAL__) return; window.__VR_V19C_LEGAL__ = true;
  var EN = /^\/en(\/|-|$)/.test(location.pathname) || (document.documentElement.lang||'').slice(0,2)==='en';
  var B = EN ? '/en' : '';
  var L = EN ? {
    legal: 'CALAVERITE Holding Company — CR 7050541080 — VAT No. 313093608700003 — Collabs Al Narjis, Othman bin Affan Rd, Al Narjis, Riyadh 13324 — retail@calaverite.sa — Prices include VAT.',
    privacy: 'Privacy Policy',
    price: 'Price includes VAT · Shipping depends on the carrier chosen at checkout — from SAR 26',
    cb: 'We use essential cookies to run the store and, with your consent, tools to measure our advertising.',
    acc: 'Accept all', ess: 'Essential only'
  } : {
    legal: 'شركة كالافيريت القابضة — السجل التجاري 7050541080 — الرقم الضريبي 313093608700003 — كولابز النرجس، طريق عثمان بن عفان، حي النرجس، الرياض 13324 — retail@calaverite.sa — الأسعار شاملة ضريبة القيمة المضافة.',
    privacy: 'سياسة الخصوصية',
    price: 'السعر شامل ضريبة القيمة المضافة · الشحن حسب الشركة المختارة عند إتمام الطلب — يبدأ من 26 ر.س',
    cb: 'نستخدم ملفات ضرورية لتشغيل المتجر، وبموافقتك أدوات لقياس الإعلانات.',
    acc: 'قبول الكل', ess: 'الضرورية فقط'
  };
  var css = '#vr-legal-line{margin:18px auto 0;max-width:1100px;padding:14px 20px 4px;border-top:1px solid rgba(239,233,223,.14);font:13px/1.9 Amiri,serif;color:rgba(239,233,223,.62);text-align:center}'+
    '#vr-legal-line a{color:#c9a46a;text-decoration:none;border-bottom:1px solid rgba(201,164,106,.4);margin:0 6px}'+
    'html.vr-en #vr-legal-line{font-family:"Cormorant Garamond",Georgia,serif;font-size:14px}'+
    '#vr-price-legal{margin:10px 0 0;font:14px/1.8 Amiri,serif;color:#6b6258}html.vr-en #vr-price-legal{font-family:"Cormorant Garamond",Georgia,serif;font-size:15px}'+
    '#vr-consent{position:fixed;inset-inline:16px;bottom:16px;z-index:2147483000;max-width:560px;margin-inline:auto;background:#0b0b0b;color:#efe9df;border:1px solid rgba(201,164,106,.35);padding:16px 18px;font:14px/1.8 Amiri,serif;display:flex;flex-wrap:wrap;gap:10px 14px;align-items:center;justify-content:space-between;box-shadow:0 10px 40px rgba(0,0,0,.35)}'+
    'html.vr-en #vr-consent{font-family:"Cormorant Garamond",Georgia,serif;font-size:15px}'+
    '#vr-consent p{flex:1 1 260px;margin:0}#vr-consent a{color:#c9a46a}#vr-consent .vr-cb-btns{display:flex;gap:8px}'+
    '#vr-consent button{cursor:pointer;padding:8px 14px;font:inherit;border:1px solid rgba(239,233,223,.5);background:transparent;color:#efe9df}'+
    '#vr-consent button.vr-acc{background:#efe9df;color:#0b0b0b;border-color:#efe9df}';
  function addCss(){ if(document.getElementById('vr-v19c-css'))return; var s=document.createElement('style'); s.id='vr-v19c-css'; s.textContent=css; document.head.appendChild(s); }
  function legalLine(){
    if (document.getElementById('vr-legal-line')) return;
    var f = document.querySelector('footer.vr-footer') || document.querySelector('footer'); if(!f) return;
    var d=document.createElement('div'); d.id='vr-legal-line';
    d.appendChild(document.createTextNode(L.legal+' '));
    var a=document.createElement('a'); a.href=B+'/pages/privacy-policy'; a.textContent=L.privacy; d.appendChild(a);
    f.appendChild(d);
  }
  function priceLine(){
    if (!/\/products\//.test(location.pathname) || document.getElementById('vr-price-legal')) return;
    var g=document.getElementById('vr-guarantee'); var p=document.createElement('p'); p.id='vr-price-legal'; p.textContent=L.price;
    if (g && g.parentNode) { g.parentNode.insertBefore(p, g); return; }
    var btn=document.querySelector('form [type=submit], button[name=add], .add-to-cart, [data-add-to-cart]');
    if (btn && btn.parentNode) btn.parentNode.insertBefore(p, btn);
  }
  var KEY='vr_consent_v1';
  function getC(){ try{return localStorage.getItem(KEY);}catch(e){return null;} }
  function setC(v){ try{localStorage.setItem(KEY,v);}catch(e){} }
  function applyC(v){ try{ if(window.ttq){ if(v==='all'&&ttq.grantConsent) ttq.grantConsent(); if(v==='essential'&&ttq.revokeConsent) ttq.revokeConsent(); } }catch(e){} }
  function consent(){
    var v=getC(); if(v){ applyC(v); return; }
    try{ if(window.ttq&&ttq.holdConsent) ttq.holdConsent(); }catch(e){}
    if (document.getElementById('vr-consent')) return;
    var c=document.createElement('div'); c.id='vr-consent'; c.setAttribute('role','dialog'); c.setAttribute('dir', EN?'ltr':'rtl');
    var p=document.createElement('p'); p.textContent=L.cb+' '; var a=document.createElement('a'); a.href=B+'/pages/privacy-policy'; a.textContent=L.privacy; p.appendChild(a); c.appendChild(p);
    var w=document.createElement('div'); w.className='vr-cb-btns';
    var b1=document.createElement('button'); b1.className='vr-acc'; b1.type='button'; b1.textContent=L.acc;
    var b2=document.createElement('button'); b2.type='button'; b2.textContent=L.ess;
    b1.onclick=function(){ setC('all'); applyC('all'); c.remove(); };
    b2.onclick=function(){ setC('essential'); applyC('essential'); c.remove(); };
    w.appendChild(b1); w.appendChild(b2); c.appendChild(w); document.body.appendChild(c);
  }
  function enBanned(){
    if(!EN) return;
    var R=[[/\bunforgettable\b/gi,'lasting'],[/\bluxurious\b/gi,'refined'],[/\bluxury\b/gi,'private'],[/\bpremium\b/gi,'considered'],[/\bleaves? a (lasting )?(mark|trail)\b/gi,'stays'],[/\ban unforgettable trail\b/gi,'a quiet presence']];
    var w=document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null); var n;
    while((n=w.nextNode())){ var p=n.parentNode&&n.parentNode.nodeName; if(p==='SCRIPT'||p==='STYLE') continue; var t=n.nodeValue, o=t; R.forEach(function(r){ t=t.replace(r[0],r[1]); }); if(t!==o) n.nodeValue=t; }
  }
  function hreflang(){
    var p=location.pathname.replace(/^\/en(\/|$)/,'/'); var o=location.origin;
    [['ar',o+p],['en',o+'/en'+(p==='/'?'/':p)],['x-default',o+p]].forEach(function(h){ if(document.querySelector('link[hreflang="'+h[0]+'"]')) return; var l=document.createElement('link'); l.rel='alternate'; l.hreflang=h[0]; l.href=h[1]; document.head.appendChild(l); });
  }
  function run(){ try{ if(EN) document.documentElement.classList.add('vr-en'); addCss(); legalLine(); priceLine(); consent(); enBanned(); hreflang(); }catch(e){ if(window.console) console.warn('[VR v19c]', e); } }
  if (document.readyState==='loading') document.addEventListener('DOMContentLoaded', run); else run();
  setTimeout(run, 1500); setTimeout(run, 4000);
})();

/* ==== VERITE SITE v19c-legal END ==== */
