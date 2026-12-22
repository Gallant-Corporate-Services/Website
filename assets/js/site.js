/* Gallant Corporate Services: small progressive-enhancement layer.
   The site is fully readable without this file. */
(function () {
  'use strict';
  var doc = document.documentElement;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Header border on scroll + mobile dock */
  var header = document.querySelector('.site-header');
  var dock = document.querySelector('.dock');
  var onScroll = function () {
    var y = window.scrollY || window.pageYOffset;
    if (header) header.classList.toggle('is-scrolled', y > 8);
    if (dock) dock.classList.toggle('is-on', y > 480);
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* Mobile navigation */
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('site-nav');
  if (toggle && nav) {
    var setOpen = function (open) {
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      nav.classList.toggle('is-open', open);
      if (header) header.classList.toggle('menu-open', open);
      document.body.classList.toggle('no-scroll', open);
    };
    toggle.addEventListener('click', function () { setOpen(toggle.getAttribute('aria-expanded') !== 'true'); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('is-open')) { setOpen(false); toggle.focus(); } });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) setOpen(false); });
    window.matchMedia('(min-width: 861px)').addEventListener('change', function (m) { if (m.matches) setOpen(false); });
  }

  /* Sections rise gently into place, once. Only what is still below the screen is ever hidden. */
  doc.classList.add('js-ready');
  if ('IntersectionObserver' in window && !reduce) {
    var rise = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { rise.unobserve(e.target); e.target.classList.add('is-up'); } }); }, { rootMargin: '0px 0px -6% 0px' });
    var groups = '.gx-head2, .section-head, .gx-nums-head, .split > div:first-child, [data-rise], .gx-run, .gx-deck, .cap-table, .svc, .gx-strip figure, .panel, .form-card';
    var sets = '.gx-firms, .gx-nums, .process, .features, .offices, .org__children, .pillars';
    var add = function (el, n) { if (el.getBoundingClientRect().top < window.innerHeight) return; el.style.setProperty('--n', n); el.classList.add('rise'); rise.observe(el); };
    document.querySelectorAll(groups).forEach(function (el) { add(el, 0); });
    document.querySelectorAll(sets).forEach(function (s) { Array.prototype.forEach.call(s.children, function (el, n) { add(el, Math.min(n, 4)); }); });
  }

  /* Services page: highlight the current item in the side index */
  var svcLinks = document.querySelectorAll('.svc-nav a');
  if (svcLinks.length && 'IntersectionObserver' in window) {
    var map = {};
    svcLinks.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
    var so = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          svcLinks.forEach(function (a) { a.classList.remove('is-active'); a.removeAttribute('aria-current'); });
          var a = map[en.target.id];
          if (a) { a.classList.add('is-active'); a.setAttribute('aria-current', 'true'); }
        }
      });
    }, { rootMargin: '-35% 0px -60% 0px' });
    Object.keys(map).forEach(function (id) { var el = document.getElementById(id); if (el) so.observe(el); });
  }

  /* Toast helper */
  var toastEl;
  function toast(msg) {
    if (!toastEl) {
      toastEl = document.createElement('div');
      toastEl.className = 'toast';
      toastEl.setAttribute('role', 'status');
      toastEl.setAttribute('aria-live', 'polite');
      document.body.appendChild(toastEl);
    }
    toastEl.textContent = msg;
    toastEl.classList.add('is-on');
    clearTimeout(toastEl._t);
    toastEl._t = setTimeout(function () { toastEl.classList.remove('is-on'); }, 2200);
  }

  /* Brand page: copy hex on swatch click */
  document.querySelectorAll('[data-copy]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var v = btn.getAttribute('data-copy');
      var done = function () { toast(v + ' copied'); };
      if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(v).then(done, function () { toast(v); });
      else toast(v);
    });
  });

  /* Hero banner: fabric reacts to pointer and scroll */
  var banner = document.querySelector('.banner');
  if (banner && !reduce) {
    var hero = banner.parentElement;
    var tx = 0, ty = 0, cx = 0, cy = 0, sy = 0, raf = 0, active = false;
    var tick = function () {
      cx += (tx - cx) * 0.06; cy += (ty - cy) * 0.06;
      banner.style.setProperty('--px', cx.toFixed(4));
      banner.style.setProperty('--py', cy.toFixed(4));
      banner.style.setProperty('--sy', sy.toFixed(4));
      if (Math.abs(tx - cx) > 0.001 || Math.abs(ty - cy) > 0.001) raf = requestAnimationFrame(tick); else raf = 0;
    };
    var kick = function () { if (!raf) raf = requestAnimationFrame(tick); };
    hero.addEventListener('pointermove', function (e) {
      var r = hero.getBoundingClientRect();
      tx = (e.clientX - r.left) / r.width - 0.5;
      ty = (e.clientY - r.top) / r.height - 0.5;
      kick();
    }, { passive: true });
    hero.addEventListener('pointerleave', function () { tx = 0; ty = 0; kick(); });
    window.addEventListener('scroll', function () {
      var h = hero.offsetHeight || 1;
      sy = Math.min(1, (window.scrollY || 0) / h);
      kick();
    }, { passive: true });
  }

  /* Stat cards count up once. The real figure never leaves the page: the count is drawn over it. */
  var nums = document.querySelectorAll('[data-count]');
  if (nums.length && 'IntersectionObserver' in window && !reduce) {
    var countUp = function (el) {
      var full = el.textContent, m = full.match(/[\d.,]+/), raw = m[0].replace(/,/g, '');
      var dec = (raw.split('.')[1] || '').length, end = parseFloat(raw), t0 = 0;
      var step = function (t) {
        if (!t0) t0 = t;
        var p = Math.min(1, (t - t0) / 1600), v = end * (1 - Math.pow(1 - p, 4));
        if (p === 1) { el.removeAttribute('data-now'); return; }
        el.setAttribute('data-now', full.replace(m[0], v.toLocaleString('en-US', { minimumFractionDigits: dec, maximumFractionDigits: dec })));
        requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    };
    var no = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { no.unobserve(e.target); countUp(e.target); } }); }, { threshold: 0.6 });
    nums.forEach(function (n) { n.setAttribute('data-now', n.textContent.replace(/[\d.,]+/, '0')); no.observe(n); });
  }

  /* Offline copy, saved after the page has finished loading */
  if ('serviceWorker' in navigator) window.addEventListener('load', function () { navigator.serviceWorker.register('/sw.js').catch(function () {}); });

  /* Year */
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = String(new Date().getFullYear()); });

  /* Enquiry form */
  var form = document.getElementById('enquiry-form');
  if (form) {
    var params = new URLSearchParams(window.location.search);
    if (params.get('sent') === '1') {
      var okPanel = document.getElementById('form-success');
      if (okPanel) { form.hidden = true; okPanel.hidden = false; }
    }
    var svc = params.get('service');
    var select = form.querySelector('#f-service');
    if (svc && select) {
      Array.prototype.forEach.call(select.options, function (o) { if (o.value === svc || o.textContent === svc) o.selected = true; });
    }

    var status = form.querySelector('.form-status');
    var submit = form.querySelector('button[type="submit"]');
    var setStatus = function (msg, kind) {
      status.textContent = msg;
      status.className = 'form-status' + (kind ? ' is-' + kind : '');
    };
    var fieldError = function (input, msg) {
      var err = document.getElementById(input.id + '-err');
      input.setAttribute('aria-invalid', msg ? 'true' : 'false');
      if (err) err.textContent = msg || '';
    };
    var today = function () { var d = new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
    form.querySelector('#f-date').min = today();
    var validate = function () {
      var firstBad = null;
      form.querySelectorAll('[required]').forEach(function (input) {
        var msg = '';
        if (input.type === 'checkbox' && !input.checked) msg = 'Please confirm to continue.';
        else if (input.type !== 'checkbox' && !input.value.trim()) msg = 'This field is required.';
        else if (input.type === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(input.value.trim())) msg = 'Enter a valid email address.';
        fieldError(input, msg);
        if (msg && !firstBad) firstBad = input;
      });
      var day = form.querySelector('#f-date');
      var late = day.value && day.value < today();
      fieldError(day, late ? 'Choose today or a later date.' : '');
      if (late && !firstBad) firstBad = day;
      return firstBad;
    };
    form.querySelectorAll('input, select, textarea').forEach(function (el) {
      el.addEventListener('blur', function () { if (el.hasAttribute('required') && el.getAttribute('aria-invalid') === 'true') validate(); });
    });

    var mailtoFallback = function (data) {
      var to = form.getAttribute('data-mailto');
      var subject = 'Enquiry: ' + (data.service || 'Event') + (data.organisation ? ' (' + data.organisation + ')' : '');
      var body = [
        'Name: ' + data.name,
        'Organisation: ' + (data.organisation || ''),
        'Email: ' + data.email,
        'Phone: ' + (data.phone || ''),
        'Event date: ' + (data.date || 'Not set'),
        'Budget: ' + (data.budget || 'Not given'),
        'Service: ' + (data.service || ''),
        '',
        data.message || ''
      ].join('\n');
      window.location.href = 'mailto:' + to + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
    };

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var bad = validate();
      if (bad) { bad.focus(); setStatus('Please check the highlighted fields.', 'err'); return; }
      if (form.querySelector('.hp input') && form.querySelector('.hp input').value) return; // bot

      var fd = new FormData(form);
      var data = {};
      fd.forEach(function (v, k) { data[k] = typeof v === 'string' ? v.trim() : v; });
      var endpoint = form.getAttribute('data-endpoint');

      submit.disabled = true;
      setStatus('Sending your enquiry…');

      var payload = {
        _subject: 'New enquiry from the website: ' + (data.service || 'Event') + (data.organisation ? ' (' + data.organisation + ')' : ''),
        _template: 'table',
        _captcha: 'false',
        _replyto: data.email,
        name: data.name, organisation: data.organisation, email: data.email, phone: data.phone,
        event_date: data.date, budget: data.budget, service: data.service, message: data.message,
        page: window.location.href
      };

      var ctrl = 'AbortController' in window ? new AbortController() : null;
      var timer = setTimeout(function () { if (ctrl) ctrl.abort(); }, 15000);

      fetch(endpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify(payload),
        signal: ctrl ? ctrl.signal : undefined
      }).then(function (r) {
        clearTimeout(timer);
        return r.json().catch(function () { return {}; }).then(function (j) {
          if (!r.ok || j.success === false || j.success === 'false') throw new Error('send failed');
        });
      }).then(function () {
        var panel = document.getElementById('form-success');
        form.hidden = true;
        if (panel) { panel.hidden = false; panel.focus(); }
      }).catch(function () {
        clearTimeout(timer);
        submit.disabled = false;
        setStatus('We could not send that automatically, so we are opening your email app with the enquiry filled in.', 'err');
        setTimeout(function () { mailtoFallback(data); }, 900);
      });
    });
  }

})();
