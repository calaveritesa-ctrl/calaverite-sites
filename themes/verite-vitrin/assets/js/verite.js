/*!
 * VÉRITÉ v2 — house behaviours (replaces the old custom-code JS field).
 * 1. TikTok pixel with consent (key vr_consent_v1, pixel from settings)
 * 2. Consent banner
 * 3. Language switch (AR at /, EN at /en)
 * 4. Campaign hero rotation per visit (theme setting) + video slots
 * 5. «السلة (n)» count in the header
 * 6. PDP: gallery dots/counter + mobile sticky buy bar
 */
(function () {
  "use strict";
  var V = window.VERITE || {};
  var KEY = "vr_consent_v1";
  var path = location.pathname;

  function getConsent() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function setConsent(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }

  /* 1. TikTok pixel ---------------------------------------------------- */
  (function pixel() {
    var id = V.tiktokPixel;
    if (!id || window.ttq) return;
    !function (w, d, t) {
      w.TiktokAnalyticsObject = t; var ttq = w[t] = w[t] || [];
      ttq.methods = ["page","track","identify","instances","debug","on","off","once","ready","alias","group","enableCookie","disableCookie","holdConsent","revokeConsent","grantConsent"];
      ttq.setAndDefer = function (o, m) { o[m] = function () { o.push([m].concat(Array.prototype.slice.call(arguments, 0))); }; };
      for (var i = 0; i < ttq.methods.length; i++) ttq.setAndDefer(ttq, ttq.methods[i]);
      ttq.instance = function (n) { for (var e = ttq._i[n] || [], r = 0; r < ttq.methods.length; r++) ttq.setAndDefer(e, ttq.methods[r]); return e; };
      ttq.load = function (e, n) {
        var u = "https://analytics.tiktok.com/i18n/pixel/events.js";
        ttq._i = ttq._i || {}; ttq._i[e] = []; ttq._i[e]._u = u; ttq._t = ttq._t || {}; ttq._t[e] = +new Date; ttq._o = ttq._o || {}; ttq._o[e] = n || {};
        var s = d.createElement("script"); s.type = "text/javascript"; s.async = true; s.src = u + "?sdkid=" + e + "&lib=" + t;
        var f = d.getElementsByTagName("script")[0]; f.parentNode.insertBefore(s, f);
      };
      ttq.load(id);
    }(window, document, "ttq");
    var c = getConsent();
    if (c === "all") ttq.grantConsent(); else if (c === "essential") ttq.revokeConsent(); else ttq.holdConsent();
    ttq.page();
    if (/\/products\//.test(path)) {
      ttq.track("ViewContent", { content_type: "product", currency: "SAR" });
      document.addEventListener("click", function (e) {
        var t = e.target && e.target.closest && e.target.closest("[data-add-to-cart-form],[data-add-to-cart],[data-buy-now-form]");
        if (t) try { ttq.track("AddToCart", { content_type: "product", currency: "SAR" }); } catch (x) {}
      }, true);
    } else {
      document.addEventListener("click", function (e) {
        var t = e.target && e.target.closest && e.target.closest("[data-add-to-cart]");
        if (t) try { ttq.track("AddToCart", { content_type: "product", currency: "SAR" }); } catch (x) {}
      }, true);
    }
    if (/\/(cart|checkout)/.test(path)) ttq.track("InitiateCheckout", { currency: "SAR" });
  })();

  function ready(fn) { if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", fn); else fn(); }

  ready(function () {
    /* 2. Consent banner ------------------------------------------------- */
    var bar = document.querySelector("[data-vr-consent]");
    if (bar && !getConsent()) bar.classList.add("is-on");
    document.addEventListener("click", function (e) {
      var b = e.target.closest && e.target.closest("[data-vr-consent-choice]");
      if (!b) return;
      var v = b.getAttribute("data-vr-consent-choice");
      setConsent(v);
      try { if (window.ttq) { v === "all" ? ttq.grantConsent() : ttq.revokeConsent(); } } catch (x) {}
      if (bar) bar.classList.remove("is-on");
    });

    /* 3. Language switch ------------------------------------------------ */
    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest("[data-vr-lang]");
      if (!a) return;
      e.preventDefault();
      var to = a.getAttribute("data-vr-lang");
      var bare = path.replace(/^\/(ar|en)(-[a-z]{2})?(?=\/|$)/i, "") || "/";
      location.href = (to === "en" ? "/en" + (bare === "/" ? "" : bare) : bare) + location.search;
    });

    var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;

    /* 4. Campaign hero: in "rotate" mode, a different perfume on each visit (no auto-playing slideshow) */
    var slides = document.querySelectorAll("[data-vr-hero-slide]");
    if (slides.length > 1) {
      var i = 0;
      try { i = (parseInt(sessionStorage.getItem("vr_hero_i") || "-1", 10) + 1) % slides.length; sessionStorage.setItem("vr_hero_i", String(i)); } catch (x) { i = Math.floor(Math.random() * slides.length); }
      slides.forEach(function (s, k) { s.hidden = k !== i; if (k === i) { var im = s.querySelector("img"); if (im) im.loading = "eager"; } });
    }

    /* 4b. Video slots: muted loops that play only on screen; never under reduced motion or save-data */
    var saveData = navigator.connection && navigator.connection.saveData;
    document.querySelectorAll("[data-vr-video]").forEach(function (box) {
      var v = box.querySelector("video"), btn = box.querySelector("[data-vr-video-toggle]"), held = !!(reduce || saveData);
      if (!v) return;
      v.muted = true;
      function label() { if (!btn) return; var on = !v.paused; btn.textContent = on ? btn.dataset.pause : btn.dataset.play; btn.setAttribute("aria-pressed", on ? "true" : "false"); }
      function play() { if (v.preload === "none") v.preload = "auto"; var p = v.play(); if (p && p.catch) p.catch(function () { label(); }); }
      v.addEventListener("play", label); v.addEventListener("pause", label);
      if (btn) btn.addEventListener("click", function () { if (v.paused) { held = false; play(); } else { held = true; v.pause(); } });
      if ("IntersectionObserver" in window) {
        new IntersectionObserver(function (en) {
          en.forEach(function (x) { if (x.isIntersecting && !held) play(); else if (!x.isIntersecting && !v.paused) v.pause(); });
        }, { threshold: 0.25 }).observe(box);
      } else if (!held) play();
      label();
    });

    /* 5. «السلة (n)»: mirror the base theme's cart badge into the header words */
    var badge = document.querySelector("[data-cart-badge]");
    var outs = document.querySelectorAll("[data-vr-cart-n]");
    function sync() { var n = badge && !badge.hidden ? (parseInt(badge.textContent, 10) || 0) : 0; outs.forEach(function (o) { if (o.textContent !== String(n)) o.textContent = String(n); }); }
    if (badge && "MutationObserver" in window) { new MutationObserver(sync).observe(badge, { childList: true, characterData: true, subtree: true, attributes: true }); }
    try { if (window.zid && zid.cart && zid.cart.get) zid.cart.get().then(function (c) { var n = 0; ((c && c.products) || []).forEach(function (l) { n += Number(l.quantity) || 0; }); outs.forEach(function (o) { o.textContent = String(n); }); }).catch(function () {}); } catch (x) {}

    /* WhatsApp tab after the first screen */
    var wa = document.querySelector(".vr-wa");
    if (wa) {
      var onS = function () { wa.classList.toggle("is-on", window.scrollY > window.innerHeight * 0.6); };
      window.addEventListener("scroll", onS, { passive: true }); onS();
    }

    /* 6. PDP ------------------------------------------------------------ */
    var track = document.querySelector("[data-vr-gallery]");
    if (track) {
      var dots = document.querySelectorAll("[data-vr-dots] span"), count = document.querySelector("[data-vr-count]");
      track.addEventListener("scroll", function () {
        var w = track.clientWidth || 1, i = Math.round(Math.abs(track.scrollLeft) / w);
        dots.forEach(function (d, k) { d.classList.toggle("is-on", k === i); });
        if (count) count.textContent = (i + 1) + " / " + dots.length;
      }, { passive: true });
    }
    var sticky = document.querySelector("[data-vr-sticky]"), actions = document.querySelector("[data-product-actions]");
    if (sticky && actions && "IntersectionObserver" in window) {
      new IntersectionObserver(function (en) {
        en.forEach(function (x) { sticky.classList.toggle("is-on", !x.isIntersecting && x.boundingClientRect.top < 0); });
      }).observe(actions);
      sticky.querySelector("button").addEventListener("click", function () {
        var b = document.querySelector("[data-add-to-cart-form]");
        if (b && !b.closest(".hidden")) b.click(); else actions.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "center" });
      });
    }
  });
})();
