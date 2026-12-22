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
        var fx = [0, -16, 16, -30, 30][d], fy = [0, 16, 16, 28, 28][d], rot = [0, -5, 5, -9, 9][d];
        c.style.transform = 'translate(' + fx + 'px,' + fy + 'px) rotate(' + rot + 'deg) scale(' + (1 - Math.ceil(d / 2) * .04) + ')';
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
      var now = Date.now(), rushed = now - lastNext < 400; lastNext = now;
      if (reduce || instant || rushed) { // clicking faster than the animation: just change the card
        cards.forEach(function (c) { clearTimeout(c._fly); c.classList.remove('is-flying'); });
        settle(true); return;
      }
      top.classList.add('is-flying');
      top.style.transform = 'perspective(1200px) translate(' + (dir * 70) + '%, -4%) rotateY(' + (dir * 40) + 'deg) rotateZ(' + (dir * 10) + 'deg)';
      layout();
      clearTimeout(top._fly);
      top._fly = setTimeout(function () { top.classList.remove('is-flying'); layout(); }, 240);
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
})();
