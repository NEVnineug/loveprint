/* LovePrint — UI behaviours (no dependencies) */
(function () {
  'use strict';
  var d = document, html = d.documentElement;
  var $ = function (s, c) { return (c || d).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); };
  var PHONE = '+380937711946';
  var EMAIL = 'loveprint29@gmail.com';
  var lockCount = 0;
  function lock(on) { lockCount += on ? 1 : -1; if (lockCount < 0) lockCount = 0; d.body.classList.toggle('no-scroll', lockCount > 0); }
  function track(ev, data) { try { (window.dataLayer = window.dataLayer || []).push(Object.assign({ event: ev }, data || {})); } catch (e) {} }

  /* ---------- header shadow ---------- */
  var header = $('[data-header]');
  if (header) {
    var onScroll = function () { header.classList.toggle('is-stuck', window.scrollY > 8); };
    onScroll(); window.addEventListener('scroll', onScroll, { passive: true });
  }

  /* ---------- mega menu & dropdown ---------- */
  var desktop = window.matchMedia('(min-width: 1101px)');
  $$('.has-mega, .has-drop').forEach(function (li) {
    var btn = $('[data-mega-toggle], [data-drop-toggle]', li), t;
    function open() { clearTimeout(t); closeAll(li); li.classList.add('is-open'); btn.setAttribute('aria-expanded', 'true'); }
    function close() { li.classList.remove('is-open'); btn.setAttribute('aria-expanded', 'false'); }
    li._close = close;
    li.addEventListener('mouseenter', function () { if (desktop.matches) { clearTimeout(t); t = setTimeout(open, 90); } });
    li.addEventListener('mouseleave', function () { if (desktop.matches) { clearTimeout(t); t = setTimeout(close, 160); } });
    li.addEventListener('focusout', function (e) { if (!li.contains(e.relatedTarget)) close(); });
    btn.addEventListener('click', function (e) {
      if (btn.hasAttribute('data-drop-toggle')) { e.preventDefault(); li.classList.contains('is-open') ? close() : open(); }
    });
    btn.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown' || ((e.key === 'Enter' || e.key === ' ') && btn.hasAttribute('data-mega-toggle') && !li.classList.contains('is-open'))) {
        if (btn.hasAttribute('data-mega-toggle') && e.key !== 'ArrowDown') return;
        e.preventDefault(); open(); var f = $('a', li.querySelector('.mega, .drop')); if (f) f.focus();
      }
    });
  });
  function closeAll(except) { $$('.has-mega, .has-drop').forEach(function (x) { if (x !== except && x._close) x._close(); }); }
  d.addEventListener('click', function (e) { if (!e.target.closest('.has-mega, .has-drop')) closeAll(); });

  /* ---------- drawer ---------- */
  var drawer = $('[data-drawer]'), burger = $('[data-burger]');
  function openDrawer() {
    drawer.hidden = false; requestAnimationFrame(function () { drawer.classList.add('is-open'); });
    burger.setAttribute('aria-expanded', 'true'); lock(true);
    setTimeout(function () { var b = $('[data-drawer-close]', drawer); b && b.focus(); }, 50);
  }
  function closeDrawer() {
    if (drawer.hidden) return;
    drawer.classList.remove('is-open'); burger.setAttribute('aria-expanded', 'false'); lock(false);
    setTimeout(function () { drawer.hidden = true; }, 320); burger.focus();
  }
  if (drawer && burger) {
    burger.addEventListener('click', openDrawer);
    drawer.addEventListener('click', function (e) {
      if (e.target === drawer || e.target.closest('[data-drawer-close]')) closeDrawer();
      else if (e.target.closest('a')) { drawer.classList.remove('is-open'); lock(false); drawer.hidden = true; }
    });
  }

  /* ---------- quote modal ---------- */
  var modal = $('[data-modal]'), lastFocus;
  function openModal(product) {
    if (!modal) return false;
    lastFocus = d.activeElement;
    var form = $('form', modal);
    resetForm(form);
    var pf = $('[data-product-field]', form), ta = $('textarea', form), lab = $('[data-modal-product]', modal);
    pf.value = product || '';
    lab.textContent = product ? '«' + product + '»' : 'вашого замовлення';
    if (product && !ta.value) ta.value = 'Цікавить: ' + product + '\n';
    modal.hidden = false; lock(true);
    setTimeout(function () { var i = $('input[name=phone]', modal); i && i.focus({ preventScroll: true }); }, 60);
    track('quote_open', { product: product || '' });
    return true;
  }
  function closeModal() { if (!modal || modal.hidden) return; modal.hidden = true; lock(false); lastFocus && lastFocus.focus && lastFocus.focus(); }
  d.addEventListener('click', function (e) {
    var q = e.target.closest('[data-quote]');
    if (q && modal && !e.metaKey && !e.ctrlKey && !e.shiftKey) {
      e.preventDefault(); closeAll();
      if (drawer && !drawer.hidden) { drawer.classList.remove('is-open'); drawer.hidden = true; lock(false); }
      openModal(q.getAttribute('data-quote'));
    }
    if (e.target.closest('[data-modal-close]')) closeModal();
  });

  /* ---------- forms ---------- */
  function fmtPhone(v) {
    var x = v.replace(/\D/g, '');
    if (x.indexOf('380') === 0) x = x.slice(2); else if (x.indexOf('80') === 0) x = x.slice(1); else if (x && x[0] !== '0') x = '0' + x;
    x = x.slice(0, 10);
    if (!x) return '';
    var out = '+38 (' + x.slice(0, 3);
    if (x.length >= 3) out += ')';
    if (x.length > 3) out += ' ' + x.slice(3, 6);
    if (x.length > 6) out += '-' + x.slice(6, 8);
    if (x.length > 8) out += '-' + x.slice(8, 10);
    return out;
  }
  function digits(v) { return v.replace(/\D/g, ''); }
  function resetForm(form) {
    if (!form) return;
    form.classList.remove('is-done', 'is-sending');
    $$('.form-success, .form-fallback', form).forEach(function (x) { x.hidden = true; });
  }
  function summary(form) {
    var f = new FormData(form), lines = ['Заявка з сайту LovePrint'];
    if (f.get('product')) lines.push('Виріб: ' + f.get('product'));
    if (f.get('name')) lines.push('Ім’я: ' + f.get('name'));
    lines.push('Телефон: ' + f.get('phone'));
    if (f.get('contact')) lines.push('Зв’язок: ' + f.get('contact'));
    if (f.get('email')) lines.push('Email: ' + f.get('email'));
    if (f.get('message')) lines.push('Замовлення: ' + String(f.get('message')).trim());
    var file = f.get('file'); if (file && file.name) lines.push('Макет: ' + file.name + ' (надішлю окремо)');
    return lines.join('\n');
  }
  $$('[data-lead-form]').forEach(function (form) {
    var phone = $('[data-phone]', form), emailField = $('.field-email', form);
    $('input[name=page]', form).value = location.href;
    phone.addEventListener('input', function () {
      var pos = phone.value.length; phone.value = fmtPhone(phone.value);
      if (digits(phone.value).length >= 12) phone.closest('.field').classList.remove('is-invalid');
    });
    phone.addEventListener('focus', function () { if (!phone.value) phone.value = '+38 (0'; });
    phone.addEventListener('blur', function () { if (digits(phone.value).length <= 3) phone.value = ''; });
    $$('input[name=contact]', form).forEach(function (r) {
      r.addEventListener('change', function () { if (emailField) emailField.hidden = r.value !== 'Email' || !r.checked; });
    });
    var drop = $('[data-file-drop]', form);
    if (drop) {
      var inp = $('input[type=file]', drop), nm = $('[data-file-name]', drop);
      inp.addEventListener('change', function () {
        var fl = inp.files && inp.files[0];
        if (fl && fl.size > 256 * 1024 * 1024) { alert('Файл більший за 256 МБ. Надішліть його, будь ласка, у месенджер або на email.'); inp.value = ''; fl = null; }
        drop.classList.toggle('has-file', !!fl); nm.textContent = fl ? fl.name : 'Прикріпити макет';
      });
      ['dragenter', 'dragover'].forEach(function (ev) { drop.addEventListener(ev, function () { drop.classList.add('is-drag'); }); });
      ['dragleave', 'drop'].forEach(function (ev) { drop.addEventListener(ev, function () { drop.classList.remove('is-drag'); }); });
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if ($('input[name=website]', form).value) return;            // honeypot
      var ok = digits(phone.value).length >= 12;
      phone.closest('.field').classList.toggle('is-invalid', !ok);
      if (!ok) { phone.focus(); return; }
      form.classList.add('is-sending');
      var text = summary(form);
      var done = function () {
        form.classList.remove('is-sending'); form.classList.add('is-done');
        var s = $('.form-success', form); s.hidden = false; s.focus({ preventScroll: true });
        track('generate_lead', { form: form.id, product: $('[data-product-field]', form).value });
      };
      var fallback = function () {
        form.classList.remove('is-sending'); form.classList.add('is-done');
        var fb = $('.form-fallback', form);
        $('[data-fb-viber]', fb).href = 'viber://chat?number=%2B' + PHONE.slice(1) + '&draft=' + encodeURIComponent(text);
        $('[data-fb-mail]', fb).href = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent('Заявка з сайту LovePrint') + '&body=' + encodeURIComponent(text);
        $('[data-fb-tg]', fb).onclick = function () { copy(text); };
        $('[data-fb-copy]', fb).onclick = function () { copy(text, this); };
        fb.hidden = false; fb.focus({ preventScroll: true });
        track('lead_fallback', { form: form.id });
      };
      if (!window.fetch || location.protocol === 'file:') { fallback(); return; }
      var ctrl = window.AbortController ? new AbortController() : null;
      var timer = setTimeout(function () { ctrl && ctrl.abort(); }, 20000);
      fetch(form.getAttribute('action'), { method: 'POST', body: new FormData(form), headers: { 'Accept': 'application/json' }, signal: ctrl ? ctrl.signal : undefined })
        .then(function (r) { clearTimeout(timer); if (!r.ok) throw new Error(r.status); return r.json(); })
        .then(function (j) { if (j && j.ok) done(); else fallback(); })
        .catch(fallback);
    });
  });
  function copy(text, btn) {
    var fin = function () { if (btn) { var t = btn.textContent; btn.textContent = 'Скопійовано ✓'; setTimeout(function () { btn.textContent = t; }, 1800); } };
    if (navigator.clipboard) navigator.clipboard.writeText(text).then(fin, fin);
    else { var ta = d.createElement('textarea'); ta.value = text; d.body.appendChild(ta); ta.select(); try { d.execCommand('copy'); } catch (e) {} ta.remove(); fin(); }
  }
  $$('[data-copy]').forEach(function (b) {
    b.addEventListener('click', function () { copy(b.getAttribute('data-copy')); b.classList.add('copied'); var t = b.textContent; b.textContent = 'Скопійовано ✓'; setTimeout(function () { b.textContent = t; b.classList.remove('copied'); }, 1600); });
  });
  $$('a[href^="tel:"], a[href^="viber:"], a[href*="t.me/"]').forEach(function (a) {
    a.addEventListener('click', function () { track('contact_click', { channel: a.href.split(':')[0] === 'https' ? 'telegram' : a.href.split(':')[0] }); });
  });

  /* ---------- product gallery thumbs ---------- */
  $$('[data-pgallery]').forEach(function (g) {
    var main = $('[data-pg-main]', g); if (!main) return;
    $$('[data-pg-thumb]', g).forEach(function (t) {
      t.addEventListener('click', function (e) {
        e.preventDefault(); e.stopPropagation();
        var mi = $('img', main), ti = $('img', t), big = t.getAttribute('href');
        mi.src = ti.src; mi.removeAttribute('srcset');
        var pre = new Image(); pre.onload = function () { mi.src = big; }; pre.src = big;
        main.setAttribute('href', big);
        $$('[data-pg-thumb]', g).forEach(function (x) { x.classList.toggle('is-active', x === t); });
      });
    });
  });

  /* ---------- lightbox ---------- */
  var lb = $('[data-lightbox]'), lbImg = lb && $('[data-lb-img]', lb), lbCap = lb && $('[data-lb-cap]', lb), items = [], idx = 0;
  function lbShow(i) {
    idx = (i + items.length) % items.length;
    var a = items[idx], im = $('img', a);
    lbImg.src = a.getAttribute('href'); lbImg.alt = im ? im.alt : '';
    lbCap.textContent = (a.getAttribute('data-cap') || (im && im.alt) || '') + (items.length > 1 ? '  ·  ' + (idx + 1) + ' / ' + items.length : '');
  }
  function lbOpen(a) {
    items = $$('[data-lb]').filter(function (x) { return !x.hasAttribute('data-pg-thumb') && x.offsetParent !== null; });
    var i = items.indexOf(a); if (i < 0) { items = [a]; i = 0; }
    lb.hidden = false; lock(true); lbShow(i); $('[data-lb-close]', lb).focus();
  }
  function lbClose() { if (lb.hidden) return; lb.hidden = true; lbImg.src = ''; lock(false); }
  if (lb) {
    d.addEventListener('click', function (e) {
      var a = e.target.closest('[data-lb]');
      if (a && !a.hasAttribute('data-pg-thumb') && !e.metaKey && !e.ctrlKey) { e.preventDefault(); lbOpen(a); }
    });
    $('[data-lb-close]', lb).addEventListener('click', lbClose);
    $('[data-lb-prev]', lb).addEventListener('click', function () { lbShow(idx - 1); });
    $('[data-lb-next]', lb).addEventListener('click', function () { lbShow(idx + 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb || e.target.tagName === 'FIGURE') lbClose(); });
    var sx = null;
    lb.addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener('touchend', function (e) { if (sx === null) return; var dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 50) lbShow(idx + (dx < 0 ? 1 : -1)); sx = null; });
  }

  /* ---------- keyboard ---------- */
  d.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { if (lb && !lb.hidden) lbClose(); else if (modal && !modal.hidden) closeModal(); else if (drawer && !drawer.hidden) closeDrawer(); else closeAll(); }
    if (lb && !lb.hidden) { if (e.key === 'ArrowRight') lbShow(idx + 1); if (e.key === 'ArrowLeft') lbShow(idx - 1); }
    if (e.key === 'Tab') {
      var box = (modal && !modal.hidden && $('.modal-dialog', modal)) || (drawer && !drawer.hidden && $('.drawer-panel', drawer)) || (lb && !lb.hidden && lb);
      if (!box) return;
      var f = $$('a[href], button:not([disabled]), input:not([type=hidden]):not([tabindex="-1"]), textarea', box).filter(function (x) { return x.offsetParent !== null; });
      if (!f.length) return;
      if (e.shiftKey && d.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
      else if (!e.shiftKey && d.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
    }
  });

  /* ---------- tabs ---------- */
  $$('[data-tabs]').forEach(function (w) {
    var tabs = $$('[role=tab]', w);
    function sel(t, focus) {
      tabs.forEach(function (x) {
        var on = x === t; x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1;
        d.getElementById(x.getAttribute('aria-controls')).hidden = !on;
      });
      if (focus) t.focus();
      if (!desktop.matches) t.scrollIntoView({ block: 'nearest', inline: 'center', behavior: 'smooth' });
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { sel(t); });
      t.addEventListener('keydown', function (e) {
        var k = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
        if (k) { e.preventDefault(); sel(tabs[(i + k + tabs.length) % tabs.length], true); }
      });
    });
  });

  /* ---------- reveal on scroll ---------- */
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: .08 });
    $$('.reveal').forEach(function (el, i) {
      var sib = el.parentElement ? Array.prototype.indexOf.call(el.parentElement.children, el) : 0;
      el.style.transitionDelay = Math.min(sib % 6, 5) * 60 + 'ms';
      io.observe(el);
    });
  } else { $$('.reveal').forEach(function (el) { el.classList.add('is-in'); }); }

  /* ---------- catalog search ---------- */
  var cs = $('[data-cat-search]');
  if (cs) {
    var norm = function (s) { return s.toLowerCase().replace(/[’'ʼ`]/g, '').replace(/ґ/g, 'г').replace(/[иі]/g, 'і').replace(/ё/g, 'е'); };
    cs.addEventListener('input', function () {
      var q = norm(cs.value.trim()), any = false;
      $$('[data-cat-group]').forEach(function (g) {
        var vis = 0;
        $$('[data-cat-item]', g).forEach(function (it) { var m = !q || norm(it.getAttribute('data-name')).indexOf(q) > -1; it.hidden = !m; if (m) vis++; });
        g.hidden = vis === 0; if (vis) any = true;
      });
      $('[data-cat-empty]').hidden = any;
    });
  }

  /* ---------- gallery: show more ---------- */
  $$('[data-gal-more]').forEach(function (b) {
    b.addEventListener('click', function () { b.closest('.gal-block').classList.add('is-open'); });
  });

  /* ---------- gallery filter ---------- */
  var gf = $('[data-gal-filter]');
  if (gf) {
    gf.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      $$('button', gf).forEach(function (x) { x.classList.toggle('is-on', x === b); x.setAttribute('aria-pressed', x === b); });
      var f = b.getAttribute('data-f');
      $$('.gal-block').forEach(function (s) { s.hidden = f !== '*' && s.getAttribute('data-g') !== f; });
    });
  }

  /* ---------- collapsible long text ---------- */
  $$('[data-collapsible]').forEach(function (el) {
    if (el.scrollHeight < 1100) return;
    el.classList.add('is-collapsed');
    var b = d.createElement('button'); b.type = 'button'; b.className = 'btn btn-secondary more-btn'; b.textContent = 'Читати повністю';
    b.setAttribute('aria-expanded', 'false');
    el.after(b);
    b.addEventListener('click', function () {
      var c = el.classList.toggle('is-collapsed');
      b.textContent = c ? 'Читати повністю' : 'Згорнути'; b.setAttribute('aria-expanded', String(!c));
      if (c) el.scrollIntoView({ behavior: 'smooth' });
    });
  });
})();
