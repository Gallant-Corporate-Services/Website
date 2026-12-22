/* Gallant interactive layer: service deck, water footer, menu.
   Every component is progressive: the page reads fine without this file. */
(function () {
  'use strict';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ------------------------------------------------------------ menu */
  var head = document.querySelector('.gx-head');
  var menuBtn = document.querySelector('[data-menu-toggle]');
  var sheet = document.getElementById('gx-menu');
  if (menuBtn && sheet) {
    var label = menuBtn.querySelector('[data-menu-label]');
    var setOpen = function (open) {
      menuBtn.setAttribute('aria-expanded', String(open));
      if (label) label.textContent = open ? 'Close' : 'Menu';
      sheet.classList.toggle('is-open', open);
      document.documentElement.classList.toggle('gx-menu-open', open);
      if (open) { var f = sheet.querySelector('a'); if (f) setTimeout(function () { f.focus({ preventScroll: true }); }, 60); }
    };
    menuBtn.addEventListener('click', function () { setOpen(menuBtn.getAttribute('aria-expanded') !== 'true'); });
    sheet.addEventListener('click', function (e) { if (e.target.closest('a') || e.target === sheet) setOpen(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && sheet.classList.contains('is-open')) { setOpen(false); menuBtn.focus(); } });
  }
  if (head) {
    var lastY = 0;
    var onS = function () {
      var y = window.scrollY || 0;
      head.classList.toggle('is-scrolled', y > 12);
      head.classList.toggle('is-hidden', y > 320 && y > lastY + 2 && !document.documentElement.classList.contains('gx-menu-open'));
      if (y < lastY - 2 || y < 320) head.classList.remove('is-hidden');
      lastY = y;
    };
    window.addEventListener('scroll', onS, { passive: true }); onS();
  }

  /* ------------------------------------------------------------ playing-card deck */
  function Deck(root) {
    var stack = root.querySelector('.gx-deck__stack');
    var cards = Array.prototype.slice.call(stack.children);
    var n = cards.length; if (!n) return;
    var order = cards.map(function (_, i) { return i; });
    var count = root.querySelector('[data-deck-count]');
    var live = root.querySelector('[data-deck-live]');
    var index = root.querySelectorAll('[data-deck-go]');
    root.classList.add('is-deck');
    /* the keyboard reaches only the side of the top card that is showing */
    function reach(c, isTop) {
      var back = c.classList.contains('is-flipped');
      c.querySelectorAll('.gx-card__front').forEach(function (a) { a.tabIndex = isTop && !back ? 0 : -1; });
      c.querySelectorAll('.gx-card__back a,.gx-card__back button').forEach(function (a) { a.tabIndex = isTop && back ? 0 : -1; });
    }
    function layout() {
      order.forEach(function (ci, depth) {
        var c = cards[ci];
        var flying = c.classList.contains('is-flying');
        c.style.zIndex = String(flying ? n + 1 : n - depth);
        c.classList.toggle('is-top', depth === 0);
        c.setAttribute('aria-hidden', depth === 0 ? 'false' : 'true');
        if (depth !== 0) c.classList.remove('is-flipped');
        reach(c, depth === 0);
        if (flying) return;
        var d = Math.min(depth, 4);
        var fx = [0, -14, 17, -30, 34][d], fy = [0, 12, 15, 26, 30][d], rot = [0, -4.5, 5.5, -10, 11][d];
        c.style.transform = 'translate(' + fx + 'px,' + fy + 'px) rotate(' + rot + 'deg) scale(' + (1 - Math.ceil(d / 2) * .02) + ')';
        c.style.opacity = depth > 4 ? '0' : '1';
      });
      var top = order[0];
      cards.forEach(function (c, ci) {
        var v = c.querySelector('video[data-src]'); if (!v) return;
        if (ci === top && !reduce) {
          if (!v.getAttribute('src')) v.src = v.getAttribute('data-src');
          var pl = v.play(); if (pl && pl.then) pl.then(function () { v.classList.add('is-playing'); }).catch(function () {});
        } else { v.pause(); v.classList.remove('is-playing'); }
      });
      if (count) count.textContent = String(top + 1).padStart(2, '0') + ' / ' + String(n).padStart(2, '0');
      index.forEach(function (b) { b.setAttribute('aria-current', String(+b.getAttribute('data-deck-go') === top)); });
      if (live) live.textContent = cards[top].getAttribute('data-name') || '';
    }
    /* The order changes at once and the leaving card flies out on its own, so fast clicks never queue or repeat a card. */
    function settle(instant) {
      if (instant) root.classList.add('is-instant');
      layout();
      if (instant) { void root.offsetWidth; root.classList.remove('is-instant'); }
    }
    var lastNext = 0;
    function next(dir, instant) {
      var top = cards[order[0]];
      top.classList.remove('is-flipped', 'is-tilt');
      if (dir > 0) order.push(order.shift()); else order.unshift(order.pop());
      var now = Date.now(), rushed = now - lastNext < 440; lastNext = now;
      if (reduce || instant || rushed) { // clicking faster than the animation: just change the card
        cards.forEach(function (c) { clearTimeout(c._fly); c.classList.remove('is-flying'); });
        settle(true); return;
      }
      top.classList.add('is-flying');
      top.style.transform = 'translate(' + (dir * 118) + '%, 34%) rotate(' + (dir * 26) + 'deg)';
      layout();
      clearTimeout(top._fly);
      top._fly = setTimeout(function () { top.classList.remove('is-flying'); layout(); }, 420);
    }
    function goTo(ci, instant) { if (ci === order[0]) return; cards[order[0]].classList.remove('is-tilt'); while (order[0] !== ci) order.push(order.shift()); settle(reduce || instant); }
    root.querySelector('[data-deck-next]').addEventListener('click', function (e) { next(1, e.detail === 0); });
    root.querySelector('[data-deck-prev]').addEventListener('click', function (e) { next(-1, e.detail === 0); });
    index.forEach(function (b) { b.addEventListener('click', function (e) { e.preventDefault(); goTo(+b.getAttribute('data-deck-go'), e.detail === 0); }); });
    root.addEventListener('keydown', function (e) {
      if (e.target.closest('input,textarea')) return;
      if (e.key === 'ArrowRight') { e.preventDefault(); next(1, true); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); next(-1, true); }
    });
    cards.forEach(function (c) {
      var flip = c.querySelector('[data-flip]');
      c.querySelectorAll('[data-flip]').forEach(function (f) {
        f.addEventListener('click', function (e) { if (moved) { e.preventDefault(); return; } c.classList.toggle('is-flipped'); reach(c, true); if (e.detail === 0) c.querySelector(c.classList.contains('is-flipped') ? '.gx-card__ask' : '.gx-card__front').focus(); f.setAttribute('aria-pressed', String(c.classList.contains('is-flipped'))); });
      });
    });
    /* drag the top card */
    var sx = 0, sy = 0, dx = 0, dy = 0, dragging = false, moved = false, pid = null, el = null, t0 = 0;
    stack.addEventListener('pointerdown', function (e) {
      if (dragging) return; // ignore a second finger
      var c = e.target.closest('.gx-card');
      if (!c || !c.classList.contains('is-top') || e.target.closest('a')) return;
      el = c; dragging = true; moved = false; sx = e.clientX; sy = e.clientY; dx = dy = 0; t0 = e.timeStamp; pid = e.pointerId;
      el.classList.add('is-drag');
    });
    window.addEventListener('pointermove', function (e) {
      if (!dragging || e.pointerId !== pid) return;
      dx = e.clientX - sx; dy = e.clientY - sy;
      if (!moved && Math.abs(dx) > 6 && Math.abs(dx) > Math.abs(dy)) { moved = true; try { el.setPointerCapture(pid); } catch (er) {} }
      if (moved) el.style.transform = 'perspective(1200px) translate(' + dx + 'px,' + (dy * .2) + 'px) rotateY(' + Math.max(-40, Math.min(40, dx * .14)) + 'deg) rotateZ(' + (dx * .045) + 'deg)';
    }, { passive: true });
    function end(e) {
      if (!dragging || e.pointerId !== pid) return; dragging = false;
      el.classList.remove('is-drag');
      var flick = Math.abs(dx) > 24 && Math.abs(dx) / Math.max(1, e.timeStamp - t0) > .2; // a quick flick is enough
      if (moved && e.type !== 'pointercancel' && (flick || Math.abs(dx) > Math.min(64, stack.offsetWidth * .2))) next(dx > 0 ? 1 : -1);
      else layout();
      setTimeout(function () { moved = false; }, 30);
    }
    window.addEventListener('pointerup', end); window.addEventListener('pointercancel', end);
    stack.addEventListener('touchmove', function (e) { if (moved) e.preventDefault(); }, { passive: false });
    /* the top card tilts toward the pointer, like a card held in the hand */
    if (!reduce && window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
      stack.addEventListener('pointermove', function (e) {
        if (dragging) return;
        var c = cards[order[0]]; if (c.classList.contains('is-flying')) return;
        var r = stack.getBoundingClientRect();
        var px = (e.clientX - r.left) / r.width - .5, py = (e.clientY - r.top) / r.height - .5;
        c.classList.add('is-tilt');
        c.style.transform = 'perspective(1200px) rotateX(' + (-py * 10).toFixed(2) + 'deg) rotateY(' + (px * 14).toFixed(2) + 'deg)';
      });
      stack.addEventListener('pointerleave', function () { var c = cards[order[0]]; c.classList.remove('is-tilt'); if (!dragging) layout(); });
    }
    /* have every photograph ready before its card is turned */
    if ('IntersectionObserver' in window) {
      var ready = new IntersectionObserver(function (en) {
        if (!en[0].isIntersecting) return; ready.disconnect();
        stack.querySelectorAll('img[loading="lazy"]').forEach(function (m) { m.loading = 'eager'; });
      }, { rootMargin: '100% 0px' });
      ready.observe(stack);
    }
    layout();
  }
  document.querySelectorAll('[data-deck]').forEach(Deck);

  /* ------------------------------------------------------------ water footer */
  var pond = document.querySelector('[data-pond]');
  if (pond && reduce) { try { pond.querySelector('svg').pauseAnimations(); } catch (er) {} }
  if (pond && !reduce) {
    var svg = pond.querySelector('svg');
    var layer = svg && svg.querySelector('[data-ripples]');
    var NS = 'http://www.w3.org/2000/svg';
    var vb = svg.viewBox.baseVal;
    var waterY = +svg.getAttribute('data-water');
    var lastR = 0;
    var drop = function (cx, big) {
      var g = document.createElementNS(NS, 'g');
      g.setAttribute('class', 'gx-ring' + (big ? ' gx-ring--big' : ''));
      g.style.transformOrigin = cx + 'px ' + waterY + 'px';
      for (var k = 0; k < 2; k++) {
        var rx = (big ? 40 : 22) + k * 18, ry = (big ? 7 : 4) + k * 3, d = '';
        for (var a = -8; a <= 188; a += 6) {
          if (Math.random() < .08) { a += 10; d += ' '; continue; }
          var r = a * Math.PI / 180, x = cx + rx * Math.cos(r), y = waterY + 2 + k * 3 + ry * Math.sin(r);
          d += (d === '' || d.slice(-1) === ' ' ? 'M' : 'L') + x.toFixed(1) + ' ' + y.toFixed(1);
        }
        var e = document.createElementNS(NS, 'path'); e.setAttribute('d', d.trim()); g.appendChild(e);
      }
      layer.appendChild(g);
      setTimeout(function () { g.remove(); }, 1900);
    };
    var toX = function (clientX) { var r = svg.getBoundingClientRect(); return vb.x + (clientX - r.left) / r.width * vb.width; };
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (en) {
        var on = en[0].isIntersecting; pond.classList.toggle('is-still', !on);
        try { if (on) svg.unpauseAnimations(); else svg.pauseAnimations(); } catch (er) {}
      }).observe(pond);
    }
  }

  /* ------------------------------------------------------------ hero: the last word */
  var heroEl = document.querySelector('[data-hero]');
  var slot = heroEl && heroEl.querySelector('[data-slot]');
  if (slot && !reduce && slot.animate) {
    var cur = function (name, style) {
      return '<span class="gx-cur" style="' + (style || '') + '"><svg viewBox="0 0 16 16"><path d="M1.5 1.5l12 4.6-5.3 2.1-2.1 5.3z"/></svg><b>' + name + '</b></span>';
    };
    var ico = function (d) { return '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="' + d + '"/></svg>'; };
    var tick = function (w) { return '<svg class="gx-tick" style="--w:' + w + 's" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 10.5l4 4 8-9"/></svg>'; };
    var scenes = [
      { k: 'planning', ms: 4100, html: 'planning<span class="gx-box"><span class="gx-box__fill"><span>planning</span></span><span class="gx-box__line"><i></i><i></i><i></i><i></i></span></span>' +
        '<span class="gx-bar"><span>' + ico('M3 5h14v12H3zM3 9h14M7 3v4M13 3v4') + '</span><span>' + ico('M10 17.5s5.5-4.6 5.5-9a5.5 5.5 0 0 0-11 0c0 4.4 5.5 9 5.5 9zM10 10.500v-3.5') + '</span><span>' + ico('M4 5h12M4 10h12M4 15h7') + 'Programme</span><span>' + ico('M7 9a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5zM2.5 16c0-2.5 2-4 4.5-4s4.5 1.5 4.5 4M13 4.200a2.5 2.5 0 0 1 0 4.600M14.5 12.300c1.8.5 3 1.8 3 3.7') + '</span></span>' + cur('Planner') },
      { k: 'delivery', ms: 3200, html: '<span class="gx-type">delivery</span><span class="gx-bar"><span><em>06:00</em>Build' + tick(1.5) + '</span><span><em>08:00</em>Doors' + tick(1.9) + '</span><span class="gx-bar__x"><em>09:00</em>Opening' + tick(2.3) + '</span></span>' + cur('On site') },
      { k: 'branding', ms: 2500, html: 'branding<svg class="gx-loop" viewBox="0 0 400 130" preserveAspectRatio="none"><path pathLength="1" d="M386 52C372 12 268 3 186 6 88 9 8 28 8 68c0 42 100 56 196 55 104-1 190-22 189-62C392 26 300 8 214 12"/></svg>' },
      { k: 'teamwork', ms: 3000, html: 'teamwork' + cur('Nairobi', '--k:#5b4ff0;--x:-4%;--y:92%;--w:.35s;--fx:-40px') + cur('Production floor', '--k:#1f8a57;--x:32%;--y:116%;--w:.55s;--fx:0px') + cur('Juba', '--k:#d9601a;--x:88%;--y:88%;--w:.75s;--fx:40px') }
    ];
    slot.textContent = '';
    var layer = scenes.map(function (s, i) {
      var w = document.createElement('span');
      w.className = 'gx-w gx-w--' + s.k + (i ? '' : ' is-on');
      if (i) w.setAttribute('aria-hidden', 'true');
      w.innerHTML = s.html;
      /* a screen reader hears one plain sentence */
      if (!i) Array.prototype.forEach.call(w.children, function (c) { c.setAttribute('aria-hidden', 'true'); });
      slot.appendChild(w);
      return w;
    });
    /* sideways-only blur, so a word looks like it is moving fast */
    var NSV = 'http://www.w3.org/2000/svg';
    var defs = document.createElementNS(NSV, 'svg');
    defs.setAttribute('width', '0'); defs.setAttribute('height', '0'); defs.setAttribute('aria-hidden', 'true');
    defs.style.position = 'absolute';
    defs.innerHTML = '<filter id="gx-mb" x="-30%" y="-10%" width="160%" height="120%"><feGaussianBlur stdDeviation="0 0"/></filter>';
    heroEl.appendChild(defs);
    var gb = defs.querySelector('feGaussianBlur');
    var blurTo = function (el, from, to, ms, done) {
      var t0 = performance.now();
      el.style.filter = 'url(#gx-mb)';
      (function step(t) {
        var p = Math.min(1, Math.max(0, (t - t0) / ms));
        var e = to > from ? p * p : 1 - Math.pow(1 - p, 3);
        gb.setAttribute('stdDeviation', (from + (to - from) * e).toFixed(1) + ' 0');
        if (p < 1) requestAnimationFrame(step); else { el.style.filter = ''; done && done(); }
      })(t0);
    };
    var links = heroEl.querySelectorAll('[data-for]');
    var chips = heroEl.querySelectorAll('[data-chip]');
    var at = 0, left = scenes[0].ms, started = 0, timer = 0, busy = false, stopped = false, seen = true;
    var fit = function () { slot.style.width = layer[at].offsetWidth + 'px'; };
    var go = function () {
      busy = true;
      var out = layer[at]; at = (at + 1) % scenes.length; var inn = layer[at];
      var px = out.offsetHeight * .3;
      out.animate([{ transform: 'none', opacity: 1 }, { transform: 'translateX(' + px + 'px)', opacity: 0 }], { duration: 190, easing: 'ease-in', fill: 'forwards' });
      Array.prototype.forEach.call(chips, function (c) { c.classList.toggle('is-on', c.getAttribute('data-chip') === scenes[at].k); });
      Array.prototype.forEach.call(links, function (a) { a.classList.toggle('is-now', a.getAttribute('data-for') === scenes[at].k); });
      blurTo(out, 0, 26, 190, function () {
        out.classList.remove('is-on', 'is-play');
        out.getAnimations().forEach(function (a) { a.cancel(); });
        inn.classList.add('is-on', 'is-play'); fit();
        inn.animate([{ transform: 'translateX(' + -px + 'px)', opacity: .1 }, { transform: 'none', opacity: 1 }], { duration: 260, easing: 'cubic-bezier(.23,1,.32,1)' });
        blurTo(inn, 26, 0, 260, function () { busy = false; });
        left = scenes[at].ms; run();
      });
    };
    var run = function () { clearTimeout(timer); if (stopped || !seen || document.hidden) return; started = performance.now(); timer = setTimeout(function () { timer = 0; go(); }, left); };
    var hold = function () { if (timer) { clearTimeout(timer); timer = 0; left = Math.max(300, left - (performance.now() - started)); } };
    var sync = function () {
      var off = stopped || !seen || document.hidden;
      heroEl.classList.toggle('is-paused', off);
      if (off) hold(); else if (!timer && !busy) run();
    };
    var btn = heroEl.querySelector('[data-hero-pause]');
    btn.hidden = false;
    btn.addEventListener('click', function () {
      stopped = !stopped; btn.setAttribute('aria-pressed', String(stopped));
      btn.setAttribute('aria-label', stopped ? 'Play the animation' : 'Pause the animation'); sync();
    });
    document.addEventListener('visibilitychange', sync);
    if ('IntersectionObserver' in window) new IntersectionObserver(function (en) { seen = en[0].isIntersecting; sync(); }).observe(heroEl);
    slot.classList.add('is-live'); fit(); layer[0].classList.add('is-play'); run();
    window.addEventListener('resize', fit);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit);
  }

  /* ------------------------------------------------------------ marked phrases light up once, when read */
  var marks = document.querySelectorAll('.gx-m, .st');
  if ('IntersectionObserver' in window) {
    var lit = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { lit.unobserve(e.target); e.target.classList.add('is-lit'); } });
    }, { rootMargin: '0px 0px -18% 0px' });
    marks.forEach(function (k) { lit.observe(k); });
  } else marks.forEach(function (k) { k.classList.add('is-lit'); });

  /* ------------------------------------------------------------ services: the word you point at shows its picture */
  var svRoot = document.querySelector('[data-services]');
  if (svRoot) {
    var svs = Array.prototype.slice.call(svRoot.querySelectorAll('.sv'));
    var shots = svRoot.querySelectorAll('[data-shot]');
    var point = function (d) {
      svs.forEach(function (x) { x.classList.toggle('is-on', x === d); });
      Array.prototype.forEach.call(shots, function (f) { f.classList.toggle('is-on', f.getAttribute('data-shot') === d.id); });
    };
    svs.forEach(function (d) {
      var sum = d.querySelector('summary');
      sum.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') point(d); });
      sum.addEventListener('focus', function () { point(d); });
      d.addEventListener('toggle', function () {
        if (!d.open) return;
        point(d);
        /* one open at a time, also where the browser does not do it itself */
        svs.forEach(function (x) { if (x !== d) x.open = false; });
      });
    });
    /* pointer gone: rest on whatever is open */
    svRoot.querySelector('.sv-list').addEventListener('pointerleave', function () { var o = svs.filter(function (x) { return x.open; })[0]; if (o) point(o); });
    var fromHash = function () {
      var d = location.hash && document.getElementById(location.hash.slice(1));
      if (d && svs.indexOf(d) > -1) { d.open = true; point(d); d.scrollIntoView({ block: 'start', behavior: 'instant' }); }
    };
    point(svs[0]); fromHash(); window.addEventListener('hashchange', fromHash);
  }

  /* ------------------------------------------------------------ one line read sideways, letters tumbling in */
  var rt = document.querySelector('[data-run-text]');
  if (rt && !reduce && window.CSS && CSS.supports('position', 'sticky')) {
    var line = rt.querySelector('.gx-run-text__line'), said = line.textContent;
    var heard = document.createElement('p'); heard.className = 'visually-hidden'; heard.textContent = said; rt.insertBefore(heard, rt.firstChild);
    line.setAttribute('aria-hidden', 'true'); line.textContent = '';
    var letters = [];
    said.split(' ').forEach(function (word) {
      var w = document.createElement('span'); w.className = 'w';
      word.split('').forEach(function (ch) {
        var c = document.createElement('span'); c.className = 'c'; c.textContent = ch; w.appendChild(c);
        letters.push({ el: c, y: Math.random() * 400 - 200, r: Math.random() * 40 - 20, x: 0, now: 1 });
      });
      line.appendChild(w);
    });
    rt.classList.add('is-live');
    var travel = 0, vw = 0, at0 = 0, sx1 = null, ticking = false;
    var measure = function () {
      vw = document.documentElement.clientWidth;
      line.style.transform = 'none';
      var base = line.getBoundingClientRect().left;
      letters.forEach(function (l) { l.el.style.transform = 'none'; });
      letters.forEach(function (l) { l.x = l.el.getBoundingClientRect().left - base; l.drawn = null; });
      travel = line.offsetWidth - vw * .3; /* the last letter ends where letters come to rest */
      rt.style.setProperty('--len', Math.round(travel * (vw < 760 ? .85 : .8)) + 'px');
      sx1 = null; wake();
    };
    /* back.out(1.2): a letter overshoots slightly, then sits */
    var back = function (p) { p -= 1; return p * p * (2.2 * p + 1.2) + 1; };
    var frame = function () {
      var b = rt.getBoundingClientRect(), room = b.height - window.innerHeight;
      var p = Math.max(0, Math.min(1, -b.top / room)), x = -p * travel, more = false;
      line.style.transform = 'translate3d(' + x.toFixed(1) + 'px,0,0)';
      letters.forEach(function (l) {
        var q = Math.max(0, Math.min(1, (vw - (l.x + x)) / (vw * .7)));  /* right edge to 30% */
        var want = 1 - back(q);
        if (sx1 === null) l.now = want; else l.now += (want - l.now) * .14; /* trails the scroll a little */
        if (Math.abs(want - l.now) < .002) l.now = want; else more = true;
        if (l.now !== l.drawn) { l.drawn = l.now; l.el.style.transform = l.now ? 'translateY(' + (l.y * l.now).toFixed(1) + '%) rotate(' + (l.r * l.now).toFixed(2) + 'deg)' : 'none'; }
      });
      sx1 = x; ticking = more;
      if (more) requestAnimationFrame(frame);
    };
    var wake = function () { if (!ticking) { ticking = true; requestAnimationFrame(frame); } };
    var near = false;
    new IntersectionObserver(function (en) { near = en[0].isIntersecting; if (near) wake(); }, { rootMargin: '50% 0px' }).observe(rt);
    window.addEventListener('scroll', function () { if (near) wake(); }, { passive: true });
    var lastW = 0;
    window.addEventListener('resize', function () { if (window.innerWidth !== lastW) { lastW = window.innerWidth; measure(); } });
    lastW = window.innerWidth; measure();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(measure);
  }

  /* ------------------------------------------------------------ divisions: a link to one company opens it */
  var dirs = document.querySelector('[data-dirs]');
  if (dirs) {
    var all = Array.prototype.slice.call(dirs.querySelectorAll('.dir'));
    all.forEach(function (d) { d.addEventListener('toggle', function () { if (d.open) all.forEach(function (x) { if (x !== d) x.open = false; }); }); });
    var openHash = function () {
      var d = location.hash && document.getElementById(location.hash.slice(1));
      if (d && all.indexOf(d) > -1) { d.open = true; d.scrollIntoView({ block: 'start', behavior: 'instant' }); }
    };
    openHash(); window.addEventListener('hashchange', openHash);
  }

  /* ------------------------------------------------------------ about: pick a company, its work lights up */
  var caps = document.querySelector('[data-caps]');
  if (caps) {
    var key = caps.querySelector('[data-caps-key]'), idle = key.textContent;
    caps.addEventListener('change', function (e) {
      var k = e.target.value, leads = 0, helps = 0;
      caps.setAttribute('data-show', k);
      caps.querySelectorAll('.cap').forEach(function (c) {
        var by = c.getAttribute('data-by').split(' ');
        var lead = by[0] === k, help = !lead && by.indexOf(k) > -1;
        if (lead) leads++; if (help) helps++;
        c.classList.toggle('is-lead', lead); c.classList.toggle('is-help', help); c.classList.toggle('is-off', k !== 'all' && !lead && !help);
      });
      key.textContent = k === 'all' ? idle : 'Leads ' + leads + (helps ? ', supports ' + helps + ' more (outlined)' : '');
    });
  }
})();
