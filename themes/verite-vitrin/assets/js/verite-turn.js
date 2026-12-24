/*!
 * VÉRITÉ — bottle turn on scroll (home). No dependencies.
 * One full turn (front to front) across the section's scroll; frames drawn to a canvas.
 * Frames preload progressively once the section is near (front, then every 12th, 6th, 3rd, then the rest),
 * so a coarse turn works early and any subset that exists is enough. Light 600 px set on phones and Save-Data; on a sharp phone screen the one frame the
 * bottle rests on is then redrawn from the 1200 px set (not under Save-Data), so the label stays crisp.
 * Under prefers-reduced-motion nothing loads beyond the still front frame and nothing moves.
 */
(function () {
  "use strict";
  var sec = document.querySelector("[data-vr-turn]");
  if (!sec) return;
  var mqReduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)");
  if (!mqReduce || mqReduce.matches) return;
  var canvas = sec.querySelector("[data-vr-turn-canvas]");
  var stage = sec.querySelector(".vr-turn__stage");
  var ctx = canvas && canvas.getContext && canvas.getContext("2d");
  if (!ctx || !stage || !("IntersectionObserver" in window)) return;

  var N = Math.max(2, Math.min(360, parseInt(sec.getAttribute("data-count"), 10) || 72));
  var conn = navigator.connection || {};
  var small = sec.getAttribute("data-frames-mobile");
  var light = !!small && (conn.saveData || matchMedia("(max-width: 767px)").matches);
  var tpl = light ? small : sec.getAttribute("data-frames");
  if (!tpl || tpl.indexOf("{n}") < 0) return;

  var frames = new Array(N), ok = new Array(N), nOk = 0, nDone = 0, started = false;
  var full = sec.getAttribute("data-frames"), sharpT = 0;
  var target = 0, pos = 0, shown = -1, raf = 0, near = false, live = false;

  function pad(i) { return (i < 10 ? "0" : "") + i; }
  function wrap(i) { return ((i % N) + N) % N; }

  function nearest(i) {
    for (var k = 0; k <= N / 2; k++) {
      if (ok[wrap(i + k)]) return wrap(i + k);
      if (ok[wrap(i - k)]) return wrap(i - k);
    }
    return -1;
  }

  function size() {
    var r = canvas.getBoundingClientRect(), d = Math.min(window.devicePixelRatio || 1, 2);
    var s = Math.round(Math.min(r.width, r.height) * d);
    if (s > 0 && canvas.width !== s) { canvas.width = canvas.height = s; shown = -1; draw(); }
  }

  function draw() {
    var i = nearest(wrap(Math.round(pos)));
    if (i < 0 || i === shown || !canvas.width) return;
    shown = i;
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.drawImage(frames[i], 0, 0, canvas.width, canvas.height);
    if (!live && nOk >= 2) { live = true; sec.classList.add("is-live"); }
    if (light && !conn.saveData && canvas.width > 600) { clearTimeout(sharpT); sharpT = setTimeout(sharpen, 140); }
  }

  /* nothing has been drawn for a moment: swap the resting frame for its 1200 px original */
  function sharpen() {
    var i = shown, im = new Image();
    if (i < 0 || !full) return;
    im.onload = function () {
      var put = function () {
        if (i !== shown) return;   // moved on meanwhile
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        ctx.drawImage(im, 0, 0, canvas.width, canvas.height);
      };
      if (im.decode) im.decode().then(put, put); else put();
    };
    im.src = full.replace("{n}", pad(i));
  }

  /* scroll progress 0..1 across the section -> one full turn (N frames, last step lands on the front again) */
  function measure() {
    // the stage is pinned from the moment the section's top reaches the header until its end; map that run
    var r = sec.getBoundingClientRect();
    var top = parseFloat(getComputedStyle(stage).top) || 0;
    var run = r.height - stage.offsetHeight;
    var p = run > 0 ? Math.max(0, Math.min(1, (top - r.top) / run)) : 0;
    target = p * N;
    sec.classList.toggle("is-moved", p > 0.015);   // the scroll cue fades once the turn begins
  }

  function tick() {
    raf = 0;
    var d = target - pos;
    // a soft follow (not a spring): the bottle trails the finger by a few frames and settles; no overshoot
    pos = Math.abs(d) < 0.02 ? target : pos + d * 0.2;
    draw();
    if (pos !== target && near) raf = requestAnimationFrame(tick);
  }
  function onScroll() { if (!near) return; measure(); if (!raf) raf = requestAnimationFrame(tick); }

  function load() {
    if (started) return;
    started = true;
    var order = [0], seen = { 0: 1 };
    [12, 6, 3, 1].forEach(function (k) { for (var i = 0; i < N; i += k) if (!seen[i]) { seen[i] = 1; order.push(i); } });
    var q = order, active = 0, MAX = light ? 3 : 4;
    function next() { while (active < MAX && q.length) one(q.shift()); }
    function settle() { active--; nDone++; next(); }
    function one(i) {
      active++;
      var im = new Image();
      im.decoding = "async";
      if ("fetchPriority" in im) im.fetchPriority = i === 0 ? "high" : "low";
      im.onload = function () {
        var fin = function () { frames[i] = im; ok[i] = true; nOk++; if (nOk === 1) size(); draw(); settle(); };
        if (im.decode) im.decode().then(fin, fin); else fin();
      };
      im.onerror = settle;   // a missing frame is skipped; its neighbours stand in
      im.src = tpl.replace("{n}", pad(i));
    }
    next();
  }

  // start loading a screen and a half before the section arrives; animate only while it is on screen
  new IntersectionObserver(function (en) { if (en[0].isIntersecting) load(); }, { rootMargin: "150% 0px 150% 0px" }).observe(sec);
  new IntersectionObserver(function (en) {
    near = en[0].isIntersecting;
    if (near) { measure(); pos = target; shown = -1; draw(); }
  }).observe(sec);
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", function () { size(); onScroll(); }, { passive: true });
  if ("ResizeObserver" in window) new ResizeObserver(size).observe(canvas);

  // if the visitor turns reduced motion on mid-visit: stop and show the still front frame
  var stop = function () { if (!mqReduce.matches) return; near = false; sec.classList.remove("is-live"); window.removeEventListener("scroll", onScroll); };
  if (mqReduce.addEventListener) mqReduce.addEventListener("change", stop);
})();
