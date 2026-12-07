/* ==== VERITE B · phase 2 (home) BEGIN 2026-12-07 ====
   Adds to the v19c homepage: (1) trust line under «اكتشف المجموعة», (2) NOIR cinematic section before the Golden Guarantee.
   Paste in the JS field BEFORE the v19c home script (it then inserts pre-paint via MutationObserver); after it also works.
   Homepage only: / , /ar , /en , /ar-sa , /en-sa (any -xx suffix). Idempotent. Never touches cart, pixel, header, footer.
   Optional config (set before this block):
   window.VR_B_CFG={noirImg:'<url of noir-marble.webp>', noirVideo:'', noirPoster:''};  (noirVideo = Motion v1 mp4/webm url; empty = image only)
   Remove this block to roll back. */
(function(){'use strict';
if(window.__VR_B2__)return;
var p=location.pathname.replace(/\/+$/,'');
if(!(p===''||/^\/(ar|en)(-[a-z]{2})?$/.test(p)))return;
window.__VR_B2__=1;
var EN=/^\/en(\/|-|$)/.test(p)||(document.documentElement.lang||'').slice(0,2)==='en';
var B=(p.match(/^\/(ar|en)(-[a-z]{2})?/)||[''])[0];
var C=window.VR_B_CFG||{};
/* default = NOIR product image already on Zid media; replace with the uploaded noir-marble.webp */
var IMG=C.noirImg||'https://img.zid.store/img/w=1200,q=78,f=auto/https://media.zid.store/431e8b7c-f423-4fc6-8e23-55fb929aecfa/9640d719-7fb6-475f-bf1c-0c023ee5cc31.webp';
var WA='https://wa.me/966559667720';
var T=EN?{
 sample:'A trial sample with every order',wa:'WhatsApp',waAria:'Chat with VÉRITÉ on WhatsApp',
 h2:'Discovered, not explained',sub:'يُكتشف ولا يُشرح',cta:'Discover NOIR',alt:'VÉRITÉ NOIR, 50 ml'
}:{
 sample:'عيّنة تجربة مع كل طلب',wa:'واتساب مباشر',waAria:'تواصل مع VÉRITÉ عبر واتساب',
 h2:'يُكتشف ولا يُشرح',sub:'Discovered, not explained',cta:'اكتشف NOIR',alt:'عطر VÉRITÉ NOIR، 50 مل'
};
var PAY=[['mada','mada'],['apple','Apple Pay'],['visa','VISA'],['tabby','tabby'],['tamara','tamara']];
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function payHTML(){
 var out='';
 PAY.forEach(function(k){
  var img=null;
  try{img=document.querySelector('footer img[src*="'+k[0]+'" i],footer img[alt*="'+k[0]+'" i]');}catch(e){}
  out+=img&&img.src&&img.complete&&img.naturalWidth>0?'<img src="'+esc(img.src)+'" alt="'+esc(k[1])+'" width="40" height="26" decoding="async">':'<b translate="no">'+esc(k[1])+'</b>';
 });
 return out;
}
function trust(h){
 if(h.querySelector('.vr-trust'))return;
 var cta=h.querySelector('.hero-copy .cta');if(!cta)return;
 var d=document.createElement('div');d.className='vr-trust';
 d.innerHTML='<span><i class="d" aria-hidden="true"></i>'+esc(T.sample)+'</span>'+
  '<span class="pay" aria-label="'+(EN?'Payment methods':'وسائل الدفع')+'">'+payHTML()+'</span>'+
  '<a href="'+WA+'" target="_blank" rel="noopener" aria-label="'+esc(T.waAria)+'"><i class="wa-dot" aria-hidden="true"></i>'+esc(T.wa)+'</a>';
 cta.insertAdjacentElement('afterend',d);
}
function noir(h){
 if(h.querySelector('.vr-noir'))return;
 var strip=h.querySelector('.strip');if(!strip)return;
 var s=document.createElement('section');s.className='vr-noir';s.setAttribute('aria-label','NOIR');
 var href=B+'/products/verite-noir-perfume';
 s.innerHTML='<div class="vr-noir-media"><img src="'+esc(IMG)+'" alt="'+esc(T.alt)+'" width="1200" height="1500" loading="lazy" decoding="async"></div>'+
  '<div class="vr-noir-copy"><div class="eyebrow lat" translate="no">NOIR</div><h2>'+esc(T.h2)+'</h2><span class="en">'+esc(T.sub)+'</span>'+
  '<a class="vr-noir-cta" href="'+esc(href)+'">'+esc(T.cta)+'</a></div>';
 strip.parentNode.insertBefore(s,strip);
 /* Motion v1 slot: only when a URL is configured, not on reduced motion / data saver; loads when near the viewport */
 if(C.noirVideo&&!(window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches)&&!(navigator.connection&&navigator.connection.saveData)&&'IntersectionObserver' in window){
  var io=new IntersectionObserver(function(en){if(!en[0].isIntersecting)return;io.disconnect();
   var v=document.createElement('video');v.muted=true;v.playsInline=true;v.loop=true;v.autoplay=true;v.preload='none';
   v.setAttribute('muted','');v.setAttribute('playsinline','');v.setAttribute('aria-hidden','true');
   if(C.noirPoster)v.poster=C.noirPoster;v.src=C.noirVideo;
   v.addEventListener('playing',function(){v.className='on';},{once:true});
   s.querySelector('.vr-noir-media').appendChild(v);var pr=v.play();if(pr&&pr.catch)pr.catch(function(){});
  },{rootMargin:'300px'});
  io.observe(s);
 }
}
function run(){try{var h=document.getElementById('vr-home');if(!h)return false;trust(h);noir(h);return !!(h.querySelector('.vr-trust')&&h.querySelector('.vr-noir'));}catch(e){if(window.console)console.warn('[VR B2]',e);return true;}}
if(run())return;
var mo=new MutationObserver(function(){if(run())mo.disconnect();});
mo.observe(document.documentElement,{childList:true,subtree:true});
setTimeout(function(){mo.disconnect();},8000);
})();
/* ==== VERITE B · phase 2 (home) END ==== */
