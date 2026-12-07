/* ==== VERITE B · phase 3 (product pages) BEGIN 2026-12-07 ====
   All product pages (/products/*, /ar-sa/products/*, /en-sa/products/*, /en/products/*): ivory ground,
   rescues dark boxes behind the name/price (computed background), adds a quiet trust row under add-to-cart.
   Never intercepts clicks/forms => TikTok pixel (ViewContent/AddToCart), Tabby/Tamara and the cart path stay as they are.
   Idempotent; re-checks for 5 s because Zid re-renders. Remove this block to roll back. */
(function(){'use strict';
if(window.__VR_B3__)return;
var p=location.pathname;
if(!/^(\/(ar|en)(-[a-z]{2})?)?\/products\//.test(p))return;
window.__VR_B3__=1;
var R=document.documentElement;R.classList.add('vr-pdp-b');
var EN=/^\/en(\/|-|$)/.test(p)||(R.lang||'').slice(0,2)==='en';
var WA='https://wa.me/966559667720';
var SKIP='header,footer,button,a,input,select,textarea,[role="button"],.vr-atc,#vr-guarantee,[class*="btn" i],picture,video,canvas,svg,[class*="gallery" i],[class*="swiper" i],[class*="slider" i]';
function lum(c){var m=c&&c.match(/rgba?\(([^)]+)\)/);if(!m)return null;var v=m[1].split(/[ ,\/]+/).filter(Boolean).map(parseFloat);
 if(v.length>3&&v[3]<.5)return null; /* transparent: not a box */
 function ch(x){x/=255;return x<=.03928?x/12.92:Math.pow((x+.055)/1.055,2.4);}
 return .2126*ch(v[0])+.7152*ch(v[1])+.0722*ch(v[2]);}
function darkBg(el){var cs=getComputedStyle(el);var L=lum(cs.backgroundColor);return L!==null&&L<.06;}
function priceEls(root){var out=[];var n=root.querySelectorAll('.vr-price,[class*="price" i],span,bdi,strong,div,p');
 for(var i=0;i<n.length&&out.length<6;i++){var t=(n[i].textContent||'').trim();
  if(t.length<24&&/\d/.test(t)&&/(ر\.?\s?س|SAR|﷼)/.test(t)&&!n[i].closest(SKIP))out.push(n[i]);}
 return out;}
function lift(){
 var main=document.querySelector('main')||document.body;if(!main)return;
 var targets=[];var h1=main.querySelector('h1');if(h1)targets.push(h1);targets=targets.concat(priceEls(main));
 targets.forEach(function(t){
  t.classList.add('vr-lift-ink');
  for(var el=t;el&&el!==document.body;el=el.parentElement){
   if(el.matches&&el.matches('header,footer'))break;
   if(darkBg(el))el.classList.add('vr-lift');
  }
 });
 /* other dark text boxes inside main (description, tabs, info cards); images/buttons/galleries excluded */
 var all=main.querySelectorAll('div,section,article,aside,ul,li,p,span');
 for(var i=0;i<all.length&&i<1500;i++){var el=all[i];
  if(el.classList.contains('vr-lift')||el.closest(SKIP))continue;
  if(el.offsetWidth<120||!(el.textContent||'').trim())continue;
  if(el.querySelector('img,picture,video')&&!el.querySelector('h1,p'))continue;
  if(darkBg(el))el.classList.add('vr-lift');
 }
}
function trust(){
 if(document.getElementById('vr-pdp-trust'))return;
 var atc=document.querySelector('.vr-atc')||(function(){var b=document.querySelectorAll('main button');for(var i=0;i<b.length;i++){if(/أضف|السلة|add to cart|add to bag/i.test(b[i].textContent||''))return b[i];}return null;})();
 if(!atc)return;
 atc.classList.add('vr-atc-b');
 var host=atc.closest('form')||atc.parentElement;if(!host||!host.parentNode)return;
 var d=document.createElement('div');d.id='vr-pdp-trust';
 d.innerHTML='<span><i class="d" aria-hidden="true"></i>'+(EN?'A trial sample with every order':'عيّنة تجربة مع كل طلب')+'</span>'+
  '<span translate="no">mada · Apple Pay · tabby · tamara</span>'+
  '<a href="'+WA+'" target="_blank" rel="noopener"><i class="wa-dot" aria-hidden="true"></i>'+(EN?'WhatsApp':'واتساب')+'</a>';
 host.parentNode.insertBefore(d,host.nextSibling);
}
function run(){try{lift();trust();}catch(e){if(window.console)console.warn('[VR B3]',e);}}
run();
document.addEventListener('DOMContentLoaded',run);window.addEventListener('load',run);
var n=0,mo=new MutationObserver(function(){if(++n>60){mo.disconnect();return;}clearTimeout(mo.t);mo.t=setTimeout(run,60);});
if(document.body)mo.observe(document.body,{childList:true,subtree:true});
setTimeout(function(){mo.disconnect();},5000);
})();
/* ==== VERITE B · phase 3 (product pages) END ==== */
