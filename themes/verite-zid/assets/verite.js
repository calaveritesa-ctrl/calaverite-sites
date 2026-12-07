/* VÉRITÉ — Zid theme behaviour. Uses Zid's cart API (window.zid.cart; falls back to legacy zid.store.cart). */
(function () {
  var doc = document.documentElement;
  doc.classList.remove('no-js');
  var L = window.VR_LOCALS || {};
  var isAr = (doc.getAttribute('lang') || 'ar') !== 'en';
  var t = function (k, ar, en) { return L[k] || (isAr ? ar : en); };

  // Mobile menu
  var tg = document.querySelector('[data-menu-toggle]'), menu = document.querySelector('[data-menu]');
  if (tg && menu) tg.addEventListener('click', function () {
    var open = menu.classList.toggle('is-open'); tg.setAttribute('aria-expanded', open);
  });

  // Quiet reveal on scroll
  var els = document.querySelectorAll('.vr-reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    els.forEach(function (el) { io.observe(el); });
  } else { els.forEach(function (el) { el.classList.add('is-in'); }); }

  // Cart API helpers
  function cartApi() {
    if (window.zid && window.zid.cart) return {
      get: function () { return window.zid.cart.get(); },
      add: function (id, q) { return window.zid.cart.addProduct({ product_id: id, quantity: q }); },
      update: function (id, q) { return window.zid.cart.updateProduct({ product_id: id, quantity: q }); },
      remove: function (id) { return window.zid.cart.removeProduct({ product_id: id }); }
    };
    if (window.zid && window.zid.store && window.zid.store.cart) {
      var c = window.zid.store.cart;
      return {
        get: function () { return c.fetch(); },
        add: function (id, q) { return c.addProduct({ data: { product_id: id, quantity: q } }); },
        update: function (id, q, lineId) { return c.updateProduct(lineId, q, id); },
        remove: function (id, lineId) { return c.removeProduct(lineId, id); }
      };
    }
    return null;
  }
  function unwrap(r) { return (r && (r.data && (r.data.cart || r.data))) || r || {}; }
  function setCount(cart) {
    var n = cart.products_count != null ? cart.products_count : (cart.products || []).reduce(function (s, p) { return s + (+p.quantity || 0); }, 0);
    document.querySelectorAll('[data-cart-count]').forEach(function (el) { el.textContent = n ? n : ''; });
  }

  // Quantity steppers
  document.querySelectorAll('[data-qty]').forEach(function (b) {
    b.addEventListener('click', function () {
      var inp = b.parentNode.querySelector('input'); inp.value = Math.max(1, (+inp.value || 1) + (+b.dataset.qty));
    });
  });

  // Add to cart (keeps Zid's own events so the TikTok pixel still records AddToCart)
  var form = document.querySelector('[data-addform]');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var api = cartApi(), msg = form.querySelector('[data-addmsg]'), btn = form.querySelector('[type=submit]');
    var id = form.product_id.value, q = +form.quantity.value || 1;
    if (!api) { form.removeAttribute('data-addform'); return form.submit(); }
    btn.disabled = true;
    Promise.resolve(api.add(id, q)).then(function (r) {
      msg.textContent = t('added', 'أُضيف إلى السلة', 'Added to bag'); setCount(unwrap(r));
    }).catch(function () {
      msg.textContent = t('add_error', 'تعذّرت الإضافة، حاول مرة أخرى', "Couldn't add — please try again");
    }).then(function () { btn.disabled = false; });
  });

  // Live cart page
  var lines = document.querySelector('[data-cart-lines]');
  function renderCart(cart) {
    if (!lines) return;
    var ps = cart.products || [];
    if (!ps.length) return;
    lines.innerHTML = '';
    ps.forEach(function (p) {
      var row = document.createElement('div'); row.className = 'vr-line';
      var img = document.createElement('img'); img.alt = ''; img.loading = 'lazy';
      var src = (p.images && p.images[0] && (p.images[0].thumbnail || (p.images[0].image && p.images[0].image.thumbnail))) || p.image || '';
      if (/^https?:\/\//.test(src)) img.src = src;
      var body = document.createElement('div'); body.className = 'vr-line__body';
      var nm = document.createElement('p'); nm.className = 'vr-line__name'; nm.textContent = p.name || '';
      var ctl = document.createElement('div'); ctl.className = 'vr-line__controls';
      var minus = document.createElement('button'); minus.textContent = '−';
      var qty = document.createElement('span'); qty.textContent = p.quantity;
      var plus = document.createElement('button'); plus.textContent = '+';
      var rm = document.createElement('button'); rm.className = 'vr-line__remove'; rm.textContent = t('remove', 'إزالة', 'Remove');
      var pid = p.product_id || p.id, lid = p.id;
      minus.onclick = function () { change(pid, Math.max(0, p.quantity - 1), lid); };
      plus.onclick = function () { change(pid, p.quantity + 1, lid); };
      rm.onclick = function () { var a = cartApi(); if (a) Promise.resolve(a.remove(pid, lid)).then(refresh); };
      ctl.append(minus, qty, plus, rm); body.append(nm, ctl);
      var pr = document.createElement('p'); pr.className = 'vr-line__price'; pr.textContent = p.formatted_total || p.total || '';
      row.append(img, body, pr); lines.appendChild(row);
    });
    var st = document.querySelector('[data-cart-subtotal]');
    if (st) st.textContent = cart.formatted_products_subtotal || cart.products_subtotal || st.textContent;
  }
  function change(pid, q, lid) { var a = cartApi(); if (!a) return; Promise.resolve(q ? a.update(pid, q, lid) : a.remove(pid, lid)).then(refresh); }
  function refresh() { var a = cartApi(); if (!a) return; Promise.resolve(a.get()).then(function (r) { var c = unwrap(r); setCount(c); renderCart(c); }).catch(function () {}); }
  window.addEventListener('load', refresh);
})();
