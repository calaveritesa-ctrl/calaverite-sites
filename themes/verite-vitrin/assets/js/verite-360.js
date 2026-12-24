/*!
 * VÉRITÉ — 360° bottle view. No dependencies.
 * Frames load only when the view is opened. Drag / swipe with inertia, arrow keys, Home = front.
 * Under prefers-reduced-motion: no intro turn, no inertia.
 */
(function () {
  "use strict";
  var dlg = document.querySelector("[data-vr360]");
  var opener = document.querySelector("[data-vr360-open]");
  if (!dlg || !opener || typeof dlg.showModal !== "function") { if (opener) opener.hidden = true; return; }

  var stage = dlg.querySelector("[data-vr360-stage]");
  var canvas = dlg.querySelector("[data-vr360-canvas]");
  var bar = dlg.querySelector("[data-vr360-progress]");
  var hint = dlg.querySelector("[data-vr360-hint]");
  var status = dlg.querySelector("[data-vr360-status]");
  var ctx = canvas.getContext("2d");
  var N = Math.max(2, parseInt(dlg.getAttribute("data-count"), 10) || 72);
  var STEP = 360 / N;
  var isAr = (document.documentElement.lang || "ar").indexOf("ar") === 0;
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;

  var frames = new Array(N), loaded = new Array(N), nLoaded = 0, started = false;
  var pos = 0;            // continuous frame position
  var shown = -1, vel = 0, raf = 0, intro = 0;

  function pad(i) { return (i < 10 ? "0" : "") + i; }
  function wrap(i) { return ((i % N) + N) % N; }
  function pickSet() {
    var small = dlg.getAttribute("data-frames-mobile");
    var c = navigator.connection || {};
    var light = small && (Math.min(screen.width, innerWidth) * (window.devicePixelRatio || 1) <= 900 || c.saveData);
    return light ? small : dlg.getAttribute("data-frames");
  }

  function size() {
    var r = stage.getBoundingClientRect(), d = Math.min(window.devicePixelRatio || 1, 2);
    var s = Math.round(Math.min(r.width, r.height) * d);
    if (s > 0 && canvas.width !== s) { canvas.width = canvas.height = s; shown = -1; draw(); }
  }

  function nearestLoaded(i) {
    for (var k = 0; k <= N / 2; k++) {
      if (loaded[wrap(i + k)]) return wrap(i + k);
      if (loaded[wrap(i - k)]) return wrap(i - k);
    }
    return -1;
  }

  function draw() {
    var i = nearestLoaded(wrap(Math.round(pos)));
    if (i < 0 || i === shown) return;
    shown = i;
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.drawImage(frames[i], 0, 0, canvas.width, canvas.height);
    var deg = Math.round(wrap(Math.round(pos)) * STEP);
    stage.setAttribute("aria-valuenow", deg);
    stage.setAttribute("aria-valuetext", isAr ? deg + " درجة" : deg + "°");
  }

  function setStatus(key) { status.textContent = status.getAttribute("data-" + key) || ""; }

  function load() {
    if (started) return;
    started = true;
    dlg.classList.add("is-loading");
    setStatus("loading");
    var tpl = pickSet(), errors = 0;
    // order: front first, then every 6th frame (a coarse turn is usable early), then the rest
    var order = [0], seen = { 0: 1 };
    [6, 3, 1].forEach(function (k) { for (var i = 0; i < N; i += k) if (!seen[i]) { seen[i] = 1; order.push(i); } });
    var q = order.slice(), active = 0, MAX = 6;
    function next() {
      while (active < MAX && q.length) fetchOne(q.shift());
    }
    function done() {
      nLoaded++;
      bar.style.transform = "scaleX(" + (nLoaded / N) + ")";
      if (nLoaded === 1) { size(); draw(); }
      if (nLoaded + errors >= N) finish();
    }
    function fetchOne(idx) {
      active++;
      var im = new Image();
      im.decoding = "async";
      im.onload = function () {
        var ok = function () { frames[idx] = im; loaded[idx] = true; active--; done(); draw(); next(); };
        im.decode ? im.decode().then(ok, ok) : ok();
      };
      im.onerror = function () { active--; errors++; if (nLoaded + errors >= N) finish(); next(); };
      im.src = tpl.replace("{n}", pad(idx));
    }
    function finish() {
      dlg.classList.remove("is-loading");
      dlg.classList.add("is-ready");
      setStatus(nLoaded ? "ready" : "error");
      if (nLoaded === N && !reduce && !intro) introTurn();
    }
    next();
  }

  /* a single, slow, easing turn that ends on the front — never under reduced motion */
  function introTurn() {
    intro = 1;
    var t0 = 0, from = pos, to = Math.round(pos) + N, D = 3600;
    function step(t) {
      if (intro !== 1) return;
      if (!t0) t0 = t;
      var x = Math.min(1, (t - t0) / D);
      var e = x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;   // ease in-out
      pos = from + (to - from) * e;
      draw();
      if (x < 1) raf = requestAnimationFrame(step); else { intro = 2; pos = wrap(Math.round(pos)); }
    }
    raf = requestAnimationFrame(step);
  }
  function stopMotion() { if (intro === 1) intro = 2; cancelAnimationFrame(raf); vel = 0; }

  /* dragging: physical direction (content follows the finger) in both LTR and RTL */
  var dragging = false, lastX = 0, lastT = 0, pxPerFrame = 8;
  stage.addEventListener("pointerdown", function (e) {
    if (e.button !== undefined && e.button !== 0) return;
    stopMotion();
    dragging = true; lastX = e.clientX; lastT = e.timeStamp;
    pxPerFrame = Math.max(4, stage.getBoundingClientRect().width * 1.1 / N);
    stage.setPointerCapture && stage.setPointerCapture(e.pointerId);
    stage.classList.add("is-drag");
    hint.classList.add("is-gone");
  });
  stage.addEventListener("pointermove", function (e) {
    if (!dragging) return;
    var dx = e.clientX - lastX, dt = Math.max(1, e.timeStamp - lastT);
    pos += dx / pxPerFrame;
    vel = 0.8 * (dx / pxPerFrame / dt) + 0.2 * vel;   // frames per ms
    lastX = e.clientX; lastT = e.timeStamp;
    draw();
  });
  function release(e) {
    if (!dragging) return;
    dragging = false;
    stage.classList.remove("is-drag");
    if (e && e.timeStamp - lastT > 80) vel = 0;
    if (reduce || Math.abs(vel) < 0.004) { vel = 0; return; }
    var prev = 0;
    function coast(t) {
      var dt = prev ? Math.min(40, t - prev) : 16; prev = t;
      pos += vel * dt;
      vel *= Math.pow(0.94, dt / 16);
      draw();
      if (Math.abs(vel) > 0.0015) raf = requestAnimationFrame(coast); else vel = 0;
    }
    raf = requestAnimationFrame(coast);
  }
  stage.addEventListener("pointerup", release);
  stage.addEventListener("pointercancel", release);
  stage.addEventListener("lostpointercapture", release);

  /* keyboard: ArrowRight turns the front to the right, ArrowLeft to the left (physical, as on screen) */
  stage.addEventListener("keydown", function (e) {
    var d = 0;
    if (e.key === "ArrowRight" || e.key === "ArrowUp") d = 1;
    else if (e.key === "ArrowLeft" || e.key === "ArrowDown") d = -1;
    else if (e.key === "PageUp") d = N / 8;
    else if (e.key === "PageDown") d = -N / 8;
    else if (e.key === "Home") { stopMotion(); pos = 0; draw(); e.preventDefault(); return; }
    if (!d) return;
    e.preventDefault(); stopMotion(); hint.classList.add("is-gone");
    pos = Math.round(pos) + d; draw();
  });

  /* open / close */
  opener.addEventListener("click", function () {
    dlg.showModal();
    document.documentElement.classList.add("vr360-open");
    size(); load();
    stage.focus({ preventScroll: true });
  });
  dlg.querySelector("[data-vr360-close]").addEventListener("click", function () { dlg.close(); });
  dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });   // backdrop
  dlg.addEventListener("close", function () {
    stopMotion(); dragging = false;
    document.documentElement.classList.remove("vr360-open");
    opener.focus({ preventScroll: true });
  });
  window.addEventListener("resize", function () { if (dlg.open) size(); });
})();
