/*!
 * VÉRITÉ v2 — house behaviours (replaces the old custom-code JS field).
 * 1. TikTok pixel with consent (key vr_consent_v1, pixel from settings)
 * 2. Consent banner
 * 3. Language switch (AR at /, EN at /en)
 * 4. Campaign hero rotation per visit (theme setting) + video slots
 * 5. «السلة (n)» count in the header
 * 6. PDP: gallery dots/counter + mobile sticky buy bar
 * 7. Motion (Sultan 23 Dec 2026): soft reveal on scroll, hero depth, ONYX light pause off-screen,
 *    card → product View Transition naming, calm add-to-cart confirmation + «السلة (n)» tick.
 *    Transform/opacity only; nothing runs under prefers-reduced-motion.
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
    function setN(o, n, tick) {
      if (o.textContent === String(n)) return;
      o.textContent = String(n);
      if (tick && !reduce) { o.classList.remove("is-tick"); void o.offsetWidth; o.classList.add("is-tick"); }
    }
    function sync() { var n = badge && !badge.hidden ? (parseInt(badge.textContent, 10) || 0) : 0; outs.forEach(function (o) { setN(o, n, true); }); }
    if (badge && "MutationObserver" in window) { new MutationObserver(sync).observe(badge, { childList: true, characterData: true, subtree: true, attributes: true }); }
    try { if (window.zid && zid.cart && zid.cart.get) zid.cart.get().then(function (c) { var n = 0; ((c && c.products) || []).forEach(function (l) { n += Number(l.quantity) || 0; }); outs.forEach(function (o) { setN(o, n, false); }); }).catch(function () {}); } catch (x) {}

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

    /* 7. Motion ---------------------------------------------------------- */
    var hasIO = "IntersectionObserver" in window;

    /* 7a. Soft reveal on scroll: only content that starts below the fold, once, staggered when several
       arrive together. JS adds the hiding class itself, so nothing is hidden if this never runs. */
    if (!reduce && hasIO) {
      var sel = [".vr-coll .vr-head", ".vr-grid > .vr-card", ".vr-feature__fig", ".vr-feature__copy",
        ".vr-guarantee > *", ".vr-closing > *", ".vr-others .vr-head", ".vr-page", ".vr-footer__top > *",
        "main > [section-id]:not(.vr-coll):not(.vr-feature)"].join(",");
      var vh = window.innerHeight || 800;
      var below = Array.prototype.filter.call(document.querySelectorAll(sel), function (el) {
        return el.getClientRects().length && el.getBoundingClientRect().top > vh * 0.92;
      });
      below = below.filter(function (el) { return !below.some(function (p) { return p !== el && p.contains(el); }); });
      var done = function (el) {
        el.addEventListener("transitionend", function f(ev) {
          if (ev.target !== el || ev.propertyName !== "transform") return;
          el.removeEventListener("transitionend", f);
          el.classList.remove("vr-rv", "is-in"); el.style.removeProperty("--vr-rv-d");
        });
      };
      var rio = new IntersectionObserver(function (en) {
        var k = 0;
        en.filter(function (x) { return x.isIntersecting; })
          .sort(function (a, b) { return a.target.compareDocumentPosition(b.target) & 2 ? 1 : -1; })
          .forEach(function (x) {
            var el = x.target; rio.unobserve(el);
            el.style.setProperty("--vr-rv-d", Math.min(k++, 4) * 70 + "ms");
            done(el); el.classList.add("is-in");
          });
      }, { rootMargin: "0px 0px -8% 0px" });
      below.forEach(function (el) { el.classList.add("vr-rv"); rio.observe(el); });
      window.addEventListener("beforeprint", function () { below.forEach(function (el) { el.classList.remove("vr-rv", "is-in"); }); });
    }

    /* 7b. Hero depth (wide screens, capable devices only) + the ONYX light rests when off screen */
    var hero = document.querySelector(".vr-hero:not([hidden])");
    var fig = hero && hero.querySelector(".vr-hero__fig");
    if (hero && hasIO) {
      var conn = navigator.connection || {};
      var lowPower = conn.saveData || (navigator.deviceMemory && navigator.deviceMemory < 4) || (navigator.hardwareConcurrency && navigator.hardwareConcurrency <= 2);
      var plx = !reduce && !lowPower && fig && fig.querySelector("picture") && window.matchMedia("(min-width: 1024px)").matches;
      var onScreen = true, ticking = false, fh = 0;
      var paint = function () {
        ticking = false;
        var y = Math.max(0, Math.min(window.scrollY * 0.12, fh * 0.055));
        fig.style.setProperty("--vr-plx", y.toFixed(1) + "px");
      };
      var onScroll = function () { if (onScreen && !ticking) { ticking = true; requestAnimationFrame(paint); } };
      if (plx) {
        fh = fig.offsetHeight;
        fig.classList.add("is-plx");
        window.addEventListener("scroll", onScroll, { passive: true });
        window.addEventListener("resize", function () { fh = fig.offsetHeight; onScroll(); }, { passive: true });
        paint();
      }
      new IntersectionObserver(function (en) {
        onScreen = en[0].isIntersecting;
        hero.classList.toggle("is-off", !onScreen);
        if (plx) fig.style.willChange = onScreen ? "transform" : "auto";
      }).observe(hero);
    }

    /* 7c. Page transition: name the clicked card's bottle so it carries into its product page
       (cross-document View Transitions). The arriving page names its own image in the head script. */
    var lastCard = null;
    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest("a.vr-card");
      lastCard = (a && !e.defaultPrevented && !e.button && !e.metaKey && !e.ctrlKey && !e.shiftKey && !e.altKey) ? a : null;
    });
    var named = [];
    var clearNames = function () { named.forEach(function (el) { el.style.viewTransitionName = ""; }); named = []; };
    window.addEventListener("pageswap", function (e) {
      if (!e.viewTransition) return;
      var to = "", el = null;
      try { to = (e.activation && e.activation.entry && e.activation.entry.url || "").split("#")[0]; } catch (x) {}
      if (lastCard) { if (to && lastCard.href.split("#")[0] === to) el = lastCard.querySelector(".vr-card__tile img"); }
      else el = document.querySelector(".vr-gal__slide:first-child img");
      lastCard = null;
      if (el) { var r = el.getBoundingClientRect(); if (r.bottom <= 0 || r.top >= window.innerHeight) el = null; }
      if (!el) return;
      el.style.viewTransitionName = "vr-bottle"; named.push(el);
      e.viewTransition.finished.then(clearNames, clearNames);
    });
    window.addEventListener("pageshow", function (e) { if (e.persisted) clearNames(); });

    /* 7d. Add to cart: a calm ✓ «أُضيفت» for the theme's 1.5 s success window */
    var live = document.createElement("p");
    live.className = "vr-sr"; live.setAttribute("role", "status");
    document.body.appendChild(live);
    window.addEventListener("cart:updated", function (e) {
      var d = (e && e.detail) || {};
      if (!d.formId || d.action !== "add") return;
      var b = document.querySelector('[data-add-to-cart-form="' + String(d.formId).replace(/"/g, "") + '"]');
      if (!b) return;
      var NS = "http://www.w3.org/2000/svg", svg = document.createElementNS(NS, "svg"), pl = document.createElementNS(NS, "polyline");
      svg.setAttribute("viewBox", "0 0 24 24"); svg.setAttribute("fill", "none"); svg.setAttribute("stroke", "currentColor");
      svg.setAttribute("stroke-linecap", "round"); svg.setAttribute("stroke-linejoin", "round"); svg.setAttribute("aria-hidden", "true");
      pl.setAttribute("points", "20 6 9 17 4 12"); svg.appendChild(pl);
      var t = document.createElement("span"); t.textContent = b.getAttribute("data-success-text") || "";
      b.replaceChildren(svg, t);
      b.classList.add("is-added");
      clearTimeout(b._vrAdded);
      var lang = document.documentElement.lang || "ar";
      live.textContent = lang.indexOf("en") === 0 ? "Added to cart" : "أُضيفت إلى السلة";
      var sb = document.querySelector(".vr-sticky .vr-btn"), sbText = sb && (sb._vrText || (sb._vrText = sb.textContent));
      if (sb) { sb.textContent = "✓ " + t.textContent; sb.classList.add("is-added"); }
      b._vrAdded = setTimeout(function () {
        b.classList.remove("is-added"); live.textContent = "";
        if (sb) { sb.classList.remove("is-added"); sb.textContent = sbText; }
      }, 1520);
    });
  });
})();
