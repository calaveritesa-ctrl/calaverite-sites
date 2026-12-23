/*!
 * VÉRITÉ — house behaviours (replaces the old custom-code JS field).
 * 1. TikTok pixel with consent (key vr_consent_v1, pixel from settings)
 * 2. Consent banner
 * 3. Language switch (AR at /, EN at /en)
 * 4. Hero film: play/pause, reduced motion, save-data
 * 5. Slow reveal on scroll
 * 6. PDP: gallery dots + mobile sticky buy bar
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

    /* 4. Hero film ------------------------------------------------------ */
    var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
    var saveData = navigator.connection && navigator.connection.saveData;
    document.querySelectorAll("[data-vr-film]").forEach(function (v) {
      var btn = document.querySelector("[data-vr-film-toggle]");
      function label(playing) {
        if (!btn) return;
        btn.setAttribute("aria-pressed", playing ? "false" : "true");
        btn.querySelector("[data-l]").textContent = playing ? btn.dataset.pause : btn.dataset.play;
      }
      if (reduce || saveData) { v.removeAttribute("autoplay"); v.pause(); label(false); }
      else { var p = v.play(); if (p && p.catch) p.catch(function () { label(false); }); label(true); }
      if (btn) btn.addEventListener("click", function () { if (v.paused) { v.play(); label(true); } else { v.pause(); label(false); } });
    });

    /* 5. Reveal ---------------------------------------------------------- */
    var els = document.querySelectorAll("[data-reveal]");
    if ("IntersectionObserver" in window && !reduce) {
      var io = new IntersectionObserver(function (en) {
        en.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add("is-in"); io.unobserve(x.target); } });
      }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
      els.forEach(function (el) { io.observe(el); });
    } else els.forEach(function (el) { el.classList.add("is-in"); });

    /* WhatsApp tab after the first screen */
    var wa = document.querySelector(".vr-wa");
    if (wa) {
      var onS = function () { wa.classList.toggle("is-on", window.scrollY > window.innerHeight * 0.6); };
      window.addEventListener("scroll", onS, { passive: true }); onS();
    }

    /* 6. PDP ------------------------------------------------------------ */
    var track = document.querySelector("[data-vr-gallery]");
    if (track) {
      var dots = document.querySelectorAll("[data-vr-dots] span");
      track.addEventListener("scroll", function () {
        var w = track.clientWidth || 1, i = Math.round(Math.abs(track.scrollLeft) / w);
        dots.forEach(function (d, k) { d.classList.toggle("is-on", k === i); });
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
