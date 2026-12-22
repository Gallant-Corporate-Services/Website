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
    var groups = '.gx-head2, .section-head, .gx-nums-head, .split > div:first-child, [data-rise], .gx-deck, .cap-table, .svc, .gx-strip figure, .panel, .form-card';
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

  /* Numbers and addresses draw themselves: random characters settle left to right. The link's real text is always what is read out. */
  var calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!calm) document.querySelectorAll('[data-scramble]').forEach(function (el, n) {
    var full = el.textContent, link = el.closest('a'), raf = 0;
    var bag = /[a-z]/i.test(full) ? 'abcdefghijklmnopqrstuvwxyz' : '0123456789';
    if (link) link.setAttribute('aria-label', link.querySelector('small').textContent + ', ' + full.replace(/\s/g, ' '));
    var draw = function () {
      cancelAnimationFrame(raf);
      el.style.width = ''; el.textContent = full; el.style.width = Math.ceil(el.getBoundingClientRect().width) + 'px';
      var t0 = performance.now(), last = 0;
      (function step(t) {
        var k = Math.max(0, (t - t0) / 950) * full.length;
        if (k >= full.length) { el.textContent = full; el.style.width = ''; return; }
        if (t - last > 38) { last = t; el.textContent = full.split('').map(function (ch, i) { return i < k || !/[a-z0-9]/i.test(ch) ? ch : bag[Math.random() * bag.length | 0]; }).join(''); }
        raf = requestAnimationFrame(step);
      })(t0);
    };
    setTimeout(draw, 350 + n * 160);
    if (link) { link.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') draw(); }); link.addEventListener('focus', draw); }
  });

  /* The real Google map, fetched only as its section comes near, and without cookies where the browser allows it */
  var map = document.querySelector('[data-map]');
  if (map) {
    var view = map.querySelector('.map__view'), from = map.querySelector('#m-from'), open = map.querySelector('[data-open]'), frame = null;
    var spot = function () { return map.querySelector('[name="spot"]:checked'); };
    var way = function () { return map.querySelector('[name="way"]:checked').value; };
    var enc = encodeURIComponent;
    var aim = function () {
      var start = from.value.trim();
      open.href = 'https://www.google.com/maps/dir/?api=1&destination=' + enc(spot().value) + (start ? '&origin=' + enc(start) : '') + '&travelmode=' + way();
    };
    var show = function () {
      var start = from.value.trim(), flag = { driving: 'd', transit: 'r', walking: 'w' }[way()];
      var url = 'https://www.google.com/maps?' + (start ? 'saddr=' + enc(start) + '&daddr=' + enc(spot().value) + '&dirflg=' + flag : 'q=' + enc(spot().value) + '&z=16') + '&output=embed';
      if (!frame) {
        frame = document.createElement('iframe');
        frame.setAttribute('credentialless', '');
        frame.title = 'Google map of our offices'; frame.referrerPolicy = 'no-referrer-when-downgrade'; frame.allowFullscreen = true;
        frame.addEventListener('load', function () { frame.classList.add('is-in'); });
        view.appendChild(frame);
      }
      if (frame.src !== url) frame.src = url;
    };
    map.addEventListener('change', function (e) { aim(); if (frame && e.target.name) show(); });
    from.addEventListener('input', aim);
    map.querySelector('[data-route]').addEventListener('submit', function (e) {
      e.preventDefault(); aim();
      if (!from.value.trim()) { from.focus(); return; }
      show(); if (view.getBoundingClientRect().top > window.innerHeight * .6) view.scrollIntoView({ block: 'center' });
    });
    var pick = function () { var o = location.hash && document.getElementById(location.hash.slice(1)); if (o && o.classList.contains('spot')) { o.querySelector('input').checked = true; aim(); if (frame) show(); } };
    aim(); pick(); window.addEventListener('hashchange', pick);
    if ('IntersectionObserver' in window) {
      var near = new IntersectionObserver(function (en) { if (en[0].isIntersecting) { near.disconnect(); show(); } }, { rootMargin: '300px 0px' });
      near.observe(view);
    } else show();
  }

  /* Enquiry form */
  var form = document.getElementById('enquiry-form');
  if (form) {
    var params = new URLSearchParams(window.location.search);
    if (params.get('sent') === '1') {
      var okPanel = document.getElementById('form-success');
      if (okPanel) { form.hidden = true; okPanel.hidden = false; }
    }
    if (params.get('sent') === '0') { form.querySelector('.form-status').textContent = 'That did not send. Please email or call us instead.'; form.querySelector('.form-status').classList.add('is-err'); form.querySelector('.send__help').hidden = false; }
    var svc = params.get('service');
    var plans = function () { return Array.prototype.slice.call(form.querySelectorAll('input[name="service"]')); };
    var planned = function () { var c = plans().filter(function (x) { return x.checked; })[0]; return c ? c.value : ''; };
    /* a link from one service arrives with that service as its own pill, already chosen; anything unknown is ignored */
    var known = ['Event strategy & production', 'MICE & conference management', 'Brand activations & experiences', 'Logistics & site operations',
      'Branded apparel, signage & merchandise', 'Sustainable event solutions', 'Vendor & supplier management', 'Financial reporting & compliance'];
    if (svc) {
      var hit = plans().filter(function (x) { return x.value === svc; })[0];
      if (!hit && known.indexOf(svc) > -1) {
        var pill = plans()[1].closest('.pick').cloneNode(true);
        hit = pill.querySelector('input'); hit.value = svc;
        pill.querySelector('span').lastChild.nodeValue = svc;
        plans()[0].closest('.pick').before(pill);
      }
      if (hit) hit.checked = true;
    }

    /* text that replaces itself letter by letter, left to right */
    var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var swap = function (node, to, ms, done) {
      var from = node.nodeValue; cancelAnimationFrame(node._swap);
      if (from === to || still) { node.nodeValue = to; if (done) done(); return; }
      var n = Math.max(from.length, to.length), t0 = performance.now();
      (function step(t) {
        var k = Math.min(n, Math.max(0, Math.floor((t - t0) / ms * (n + 1))));
        node.nodeValue = to.slice(0, k) + from.slice(k);
        if (k < n) node._swap = requestAnimationFrame(step); else { node.nodeValue = to; if (done) done(); }
      })(t0);
    };
    var firstText = function (el) { return el && el.firstChild && el.firstChild.nodeType === 3 ? el.firstChild : null; };

    /* the headline names what they are planning */
    var topic = firstText(document.querySelector('#pg-title .gx-m'));
    var topics = { 'Conference or MICE': 'your conference', 'Public-sector convening': 'your convening', 'Brand activation or launch': 'your launch', 'AGM or corporate event': 'your AGM',
      'Branding, apparel & signage': 'your branding', 'Sustainable events': 'your green event', 'Something else': 'your idea', 'MICE & conference management': 'your conference',
      'Brand activations & experiences': 'your activation', 'Logistics & site operations': 'your logistics', 'Branded apparel, signage & merchandise': 'your branding',
      'Sustainable event solutions': 'your green event', 'Vendor & supplier management': 'your suppliers', 'Financial reporting & compliance': 'your reporting' };
    var retitle = function () { if (topic) swap(topic, topics[planned()] || 'your event', 620); };
    plans().forEach(function (x) { x.addEventListener('change', function () { retitle(); fieldError(form.querySelector('#f-service'), ''); }); });
    if (svc && topics[svc]) setTimeout(retitle, 900);

    /* the form says hello once it knows a name */
    var hello = document.querySelector('[data-greet]'), greet = hello.appendChild(document.createTextNode(''));
    form.querySelector('#f-name').addEventListener('change', function () {
      var who = this.value.trim().split(/\s+/)[0].slice(0, 16);
      if (greet) swap(greet, who ? 'Nice to meet you, ' + who : '', 700);
    });

    var status = form.querySelector('.form-status');
    var submit = form.querySelector('button[type="submit"]');
    var word = firstText(submit.querySelector('.send__t')), backTo = 0;
    /* the button says exactly what is happening, and stretches to fit it */
    var say = function (text, done) {
      clearTimeout(backTo);
      var had = submit.offsetWidth, was = word.nodeValue;
      word.nodeValue = text; submit.style.width = ''; var will = submit.offsetWidth; word.nodeValue = was;
      submit.style.width = had + 'px'; void submit.offsetWidth; submit.style.width = will + 'px';
      swap(word, text, 420, done);
    };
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
    form.querySelector('#f-date').addEventListener('input', function () { this.classList.toggle('is-set', !!this.value); });
    var validate = function () {
      var firstBad = null;
      form.querySelectorAll('[required]').forEach(function (input) {
        var msg = '';
        if (input.type === 'radio') { if (!planned()) msg = 'Pick the closest one.'; }
        else if (input.type === 'checkbox' && !input.checked) msg = 'Please confirm to continue.';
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

    /* the last line grows with what is typed */
    var more = form.querySelector('#f-msg');
    var grow = function () { more.style.height = 'auto'; more.style.height = Math.min(more.scrollHeight + 2, 420) + 'px'; };
    more.addEventListener('input', grow);

    var mailtoLink = function (data) {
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
      return 'mailto:' + to + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
    };

    /* what they wrote goes into an envelope while it sends; the wax seal goes on only when it has really been sent */
    var post = document.querySelector('[data-post]'), tale = post.querySelector('.post__say'), shut = null, clock = [];
    form.addEventListener('focusin', function () { post.querySelectorAll('img').forEach(function (i) { new Image().src = i.src; }); }, { once: true });
    var after = function (ms, fn) { clock.push(setTimeout(fn, ms)); };
    var mail = {
      start: function (data) {
        post.querySelector('[data-letter]').textContent = 'We are planning ' + (topics[data.service] || 'your event').replace(/^your/, 'our') + '. ' + data.message.slice(0, 150);
        post.querySelector('[data-sign]').textContent = data.name.slice(0, 40);
        shut = new Promise(function (ok) {
          if (still) { ok(); return; }
          after(450, function () {
            form.hidden = true; post.hidden = false; post.className = 'post'; tale.textContent = 'Sending your enquiry';
            post.scrollIntoView({ block: 'center' });
            after(900, function () { post.classList.add('is-tucked'); });
            after(1750, function () { post.classList.add('is-shut'); });
            after(3150, ok);
          });
        });
      },
      stop: function () { clock.forEach(clearTimeout); clock = []; post.hidden = true; form.hidden = false; },
      seal: function (then) {
        shut.then(function () {
          form.hidden = true; post.hidden = false; post.classList.add('is-tucked', 'is-shut');
          if (still) { post.hidden = true; then(); return; }
          post.classList.add('is-stamped');
          setTimeout(function () { post.classList.add('is-sealed'); tale.textContent = 'Sent'; }, 620);
          /* a moment to see the seal, then it is on its way and the thank-you takes its place */
          setTimeout(function () { post.classList.add('is-gone'); }, 2150);
          setTimeout(function () { post.hidden = true; then(); }, 3000);
        });
      }
    };

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var bad = validate();
      if (bad) { bad.focus(); setStatus('Please check the highlighted fields.', 'err'); say('Almost there'); backTo = setTimeout(function () { say('Send enquiry'); }, 1800); return; }
      if (form.querySelector('.hp input') && form.querySelector('.hp input').value) return; // bot

      var fd = new FormData(form);
      var data = {};
      fd.forEach(function (v, k) { data[k] = typeof v === 'string' ? v.trim() : v; });
      var endpoint = form.getAttribute('data-endpoint');

      submit.disabled = true;
      submit.classList.add('is-busy');
      form.querySelector('.send__help').hidden = true;
      say('Sending');
      setStatus('Sending your enquiry…');
      mail.start(data);

      var payload = {
        name: data.name, organisation: data.organisation, email: data.email, phone: data.phone,
        date: data.date, budget: data.budget, service: data.service, message: data.message, consent: true
      };

      var ctrl = 'AbortController' in window ? new AbortController() : null;
      var timer = setTimeout(function () { if (ctrl) ctrl.abort(); }, 20000);

      fetch(endpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify(payload),
        signal: ctrl ? ctrl.signal : undefined
      }).then(function (r) {
        clearTimeout(timer);
        return r.json().catch(function () { return {}; }).then(function (j) {
          if (!r.ok || j.success === false || j.success === 'false') throw new Error(j.message || 'status ' + r.status);
        });
      }).then(function () {
        var panel = document.getElementById('form-success');
        submit.classList.remove('is-busy'); submit.classList.add('is-sent');
        setStatus('');
        say('Sent');
        mail.seal(function () { tale.textContent = ''; if (panel) { panel.hidden = false; panel.focus({ preventScroll: true }); if (!still) { var top = panel.getBoundingClientRect().top; if (top < 90 || top > window.innerHeight * .4) window.scrollBy({ top: top - 120, behavior: 'smooth' }); } } });
      }).catch(function (why) {
        if (window.console) console.warn('Enquiry not sent:', why && why.message);
        clearTimeout(timer); mail.stop();
        submit.disabled = false; submit.classList.remove('is-busy');
        say('Try again');
        setStatus('That did not send, but nothing you typed is lost. You can send it from your email app instead.', 'err');
        var help = form.querySelector('.send__help');
        help.querySelector('[data-help-mail]').href = mailtoLink(data); help.hidden = false;
        help.scrollIntoView({ block: 'center', behavior: still ? 'auto' : 'smooth' });
      });
    });
  }

})();
