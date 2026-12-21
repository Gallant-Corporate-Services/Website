/* Gallant interactive layer: banner cloth, service deck, swipe cards, water footer, menu.
   Every component is progressive: the page reads fine without this file. */
(function () {
  'use strict';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var coarse = window.matchMedia && window.matchMedia('(pointer: coarse)').matches;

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

  /* ------------------------------------------------------------ cloth */
  var VS = 'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}';
  var FS = [
    'precision highp float;',
    'uniform vec2 uRes;uniform float uTime;uniform float uDpr;uniform vec3 uCol;uniform vec2 uMouse;uniform float uHover;',
    'uniform vec4 uRip[6];uniform vec2 uWind;uniform float uInk;uniform vec2 uDir;uniform float uGust;',
    'uniform sampler2D uImg;uniform float uHasImg;uniform vec2 uImgSz;',
    'float h(vec2 p,float asp){',
    '  float t=uTime;',
    '  float g=.75+.25*sin(t*.23+p.x*.4);',
    '  float w=.018*sin(p.x*1.9-t*.95+sin(p.y*1.3+t*.27)*1.2+uWind.x*2.)',
    '        +.008*sin(p.x*3.8+p.y*1.2-t*1.55)',
    '        +.0028*sin(p.x*8.1-p.y*2.6-t*2.5+uWind.y*3.);',
    '  w*=g;',
    /* gust pushed by the pointer: billows run ahead of the movement */
    '  vec2 d=p-uMouse;float al=dot(d,uDir);float ac=dot(d,vec2(-uDir.y,uDir.x));',
    '  float lane=exp(-ac*ac*5.)*smoothstep(-.25,.05,al)*exp(-max(al,0.)*1.6);',
    '  w+=uGust*.03*lane*sin(al*8.5-t*6.);',
    '  w+=uHover*.02*exp(-dot(d,d)*14.);',
    '  for(int i=0;i<6;i++){vec4 R=uRip[i];float a=t-R.z;if(a>0.&&a<3.5){',
    '    float dd=length(p-R.xy);float k=dd-a*.38;',
    '    w+=R.w*.012*exp(-a*1.4)*sin(k*24.)*exp(-k*k*30.);}}',
    /* tied at the grommets: the edges move less than the middle */
    '  float e=smoothstep(0.,.14,p.y)*smoothstep(0.,.14,1.-p.y)*smoothstep(0.,.12,p.x)*smoothstep(0.,.12,asp-p.x);',
    '  return w*mix(.3,1.,e);}',
    'void main(){',
    '  vec2 uv=gl_FragCoord.xy/uRes;float asp=uRes.x/uRes.y;',
    '  vec2 p=vec2(uv.x*asp,uv.y);',
    '  float e=1.5/uRes.y;',
    '  float h0=h(p,asp);float hx=h(p+vec2(e,0.),asp);float hy=h(p+vec2(0.,e),asp);',
    '  vec3 n=vec3(-(hx-h0)/e,-(hy-h0)/e,1.);',
    /* woven scrim showing through the PVC face */
    '  vec2 c=gl_FragCoord.xy/uDpr+n.xy*18.;float A=6.2832/4.6;',
    '  vec2 bump=-.5*vec2(sin(c.x*A),sin(c.y*A));',
    '  n.xy+=bump*mix(.11,.08,uInk);n=normalize(n);',
    '  vec3 L=normalize(vec3(-.42,.62,.66));float dif=dot(n,L);float f0=L.z;',
    '  vec3 Hh=normalize(L+vec3(0.,0.,1.));',
    '  float sh=max(pow(max(dot(n,Hh),0.),14.)-pow(Hh.z,14.),0.)*mix(.10,.16,uInk);',
    '  float shade=1.005+.42*(dif-f0)+h0*.8;',
    /* a photo printed on the vinyl: top of the banner, fading into plain vinyl where the words sit */
    '  vec3 base=uCol;float a=0.;',
    '  if(uHasImg>.5){',
    '    vec2 q=vec2(uv.x,1.-uv.y);float R=.64;',
    '    float bA=uRes.x/(uRes.y*R);float iA=uImgSz.x/uImgSz.y;',
    '    vec2 iu=vec2(q.x,q.y/R);',
    '    if(bA>iA){iu.y=(iu.y-.42)*(iA/bA)+.42;}else{iu.x=(iu.x-.5)*(bA/iA)+.5;}',
    '    iu+=n.xy*.010;',
    '    vec3 im=texture2D(uImg,clamp(iu,.001,.999)).rgb;',
    '    a=1.-smoothstep(.30,.60,q.y);im=mix(vec3(dot(im,vec3(.3,.59,.11))),im,.82);',
    '    base=mix(uCol,im*.94+.04,a);}',
    '  vec3 col=base*shade+sh*(1.-.6*a);col=min(col,vec3(1.));',
    '  float nz=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453);',
    '  col+=(nz-.5)/255.;',
    '  gl_FragColor=vec4(col,1.);}'
  ].join('\n');

  function hex(c) { var v = parseInt(c.replace('#', ''), 16); return [(v >> 16 & 255) / 255, (v >> 8 & 255) / 255, (v & 255) / 255]; }

  function Cloth(host) {
    var canvas = document.createElement('canvas');
    canvas.className = 'gx-cloth__gl';
    canvas.setAttribute('aria-hidden', 'true');
    var gl = canvas.getContext('webgl', { antialias: false, alpha: false, premultipliedAlpha: false, powerPreference: 'low-power' });
    if (!gl) return;
    function sh(type, src) { var s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) { throw new Error(gl.getShaderInfoLog(s)); } return s; }
    var pr;
    try {
      pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr);
      if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) return;
    } catch (err) { return; }
    gl.useProgram(pr);
    var buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    var loc = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
    var U = {}; ['uRes', 'uTime', 'uDpr', 'uCol', 'uMouse', 'uHover', 'uRip', 'uWind', 'uInk', 'uDir', 'uGust', 'uImg', 'uHasImg', 'uImgSz'].forEach(function (k) { U[k] = gl.getUniformLocation(pr, k); });
    host.insertBefore(canvas, host.firstChild);
    host.classList.add('is-gl');
    var global = host.hasAttribute('data-cloth-global'), lastScroll = 0;
    var col = hex(host.getAttribute('data-cloth') || '#efe9dc');
    gl.uniform3fv(U.uCol, col);
    gl.uniform1f(U.uInk, host.hasAttribute('data-cloth-ink') ? 1 : 0);
    gl.uniform1f(U.uHasImg, 0); gl.uniform2f(U.uImgSz, 1, 1);
    var imgSrc = ((window.innerWidth <= 860 && host.getAttribute('data-cloth-img-sm')) || host.getAttribute('data-cloth-img'));
    if (imgSrc) {
      var im = new Image(); im.decoding = 'async';
      im.onload = function () {
        var tx = gl.createTexture(); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, tx);
        gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false);
        gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, im);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
        gl.uniform1i(U.uImg, 0); gl.uniform2f(U.uImgSz, im.naturalWidth, im.naturalHeight); gl.uniform1f(U.uHasImg, 1);
        host.classList.add('is-img'); kick();
      };
      im.src = imgSrc;
    }
    var rips = new Float32Array(24); for (var i = 0; i < 6; i++) rips[i * 4 + 2] = -99;
    var dir = [1, 0], gust = 0, tGust = 0, lastMv = 0;
    var ri = 0, mouse = [0.5, 0.5], tMouse = [0.5, 0.5], hover = 0, tHover = 0, wind = [0, 0], tWind = [0, 0];
    var scale = Math.min(window.devicePixelRatio || 1, coarse || host.hasAttribute('data-cloth-global') ? 1 : 1.5), W = 0, H = 0;
    var t0 = performance.now(), visible = true, raf = 0, slow = 0, lastT = 0;
    function size() {
      var r = host.getBoundingClientRect();
      W = Math.max(1, Math.round(r.width * scale)); H = Math.max(1, Math.round(r.height * scale));
      canvas.width = W; canvas.height = H; gl.viewport(0, 0, W, H);
      gl.uniform2f(U.uRes, W, H); gl.uniform1f(U.uDpr, scale);
    }
    size();
    var ro = 'ResizeObserver' in window ? new ResizeObserver(function () { size(); if (reduce) draw(performance.now()); }) : null;
    if (ro) ro.observe(host); else window.addEventListener('resize', size);
    function now() { return (performance.now() - t0) / 1000; }
    function toUV(x, y) { var r = host.getBoundingClientRect(); return [(x - r.left) / r.width * (r.width / r.height), 1 - (y - r.top) / r.height]; }
    function ripple(uv, s) { rips[ri * 4] = uv[0]; rips[ri * 4 + 1] = uv[1]; rips[ri * 4 + 2] = now(); rips[ri * 4 + 3] = s; ri = (ri + 1) % 6; }
    var lastRip = 0, lastPt = null;
    function move(x, y, isTouch) {
      var uv = toUV(x, y); tMouse = uv; tHover = 1;
      var t = now();
      if (lastPt) {
        var dx = uv[0] - lastPt[0], dy = uv[1] - lastPt[1], d = Math.sqrt(dx * dx + dy * dy);
        var dt = Math.max(.008, t - lastMv), sp = d / dt;
        if (d > .0005) { var k = Math.min(1, d * 18); dir[0] += (dx / d - dir[0]) * k; dir[1] += (dy / d - dir[1]) * k; var dl = Math.hypot(dir[0], dir[1]) || 1; dir[0] /= dl; dir[1] /= dl; }
        tGust = Math.min(1, Math.max(tGust, sp * (isTouch ? .9 : .6)));
        if (t - lastRip > (isTouch ? .12 : .2) && d > .02) { ripple(uv, Math.min(1, .3 + d * 7)); lastRip = t; }
      }
      lastMv = t;
      lastPt = uv; kick();
    }
    /* the page-wide backdrop sits behind everything, so it listens to the whole window */
    var src = global ? window : host;
    src.addEventListener('pointermove', function (e) { if (e.pointerType !== 'touch') move(e.clientX, e.clientY, false); }, { passive: true });
    (global ? document.documentElement : host).addEventListener('pointerleave', function () { tHover = 0; lastPt = null; });
    src.addEventListener('pointerdown', function (e) { ripple(toUV(e.clientX, e.clientY), 1.2); kick(); }, { passive: true });
    src.addEventListener('touchmove', function (e) { var t = e.touches[0]; if (t) move(t.clientX, t.clientY, true); }, { passive: true });
    src.addEventListener('touchend', function () { tHover = 0; lastPt = null; }, { passive: true });
    if (global) window.addEventListener('scroll', function () { var y = window.scrollY, d = y - (lastScroll || y); lastScroll = y; if (Math.abs(d) > 2) { tGust = Math.min(1, tGust + Math.abs(d) * .004); dir = [0, d > 0 ? 1 : -1]; kick(); } }, { passive: true });
    if (coarse && 'DeviceOrientationEvent' in window && typeof DeviceOrientationEvent.requestPermission !== 'function') {
      window.addEventListener('deviceorientation', function (e) {
        if (e.gamma == null) return;
        tWind = [Math.max(-1, Math.min(1, e.gamma / 35)), Math.max(-1, Math.min(1, ((e.beta || 45) - 45) / 35))];
      }, { passive: true });
    }
    function draw(ms) {
      var t = reduce ? 6.0 : now();
      mouse[0] += (tMouse[0] - mouse[0]) * .08; mouse[1] += (tMouse[1] - mouse[1]) * .08;
      hover += (tHover - hover) * .05;
      gust += (tGust - gust) * .09; tGust *= .955;
      gl.uniform2f(U.uDir, dir[0], dir[1]); gl.uniform1f(U.uGust, gust);
      wind[0] += (tWind[0] - wind[0]) * .03; wind[1] += (tWind[1] - wind[1]) * .03;
      gl.uniform1f(U.uTime, t); gl.uniform2f(U.uMouse, mouse[0], mouse[1]); gl.uniform1f(U.uHover, hover);
      gl.uniform2f(U.uWind, wind[0], wind[1]); gl.uniform4fv(U.uRip, rips);
      gl.drawArrays(gl.TRIANGLES, 0, 3);
    }
    function loop(ms) {
      raf = 0;
      if (!visible || document.hidden) return;
      var dt = lastT ? ms - lastT : 16; lastT = ms;
      if (dt > 34) { slow++; if (slow > 40 && scale > .6) { scale = Math.max(.6, scale * .75); size(); slow = 0; } } else if (slow > 0) slow--;
      draw(ms);
      raf = requestAnimationFrame(loop);
    }
    function kick() { if (reduce) { draw(); return; } if (!raf && visible && !document.hidden) { lastT = 0; raf = requestAnimationFrame(loop); } }
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (en) { visible = en[0].isIntersecting; if (visible) kick(); }, { rootMargin: '80px' }).observe(host);
    }
    document.addEventListener('visibilitychange', function () { if (!document.hidden) kick(); });
    if (reduce) { draw(); } else kick();
  }
  document.querySelectorAll('[data-cloth]').forEach(function (el) { try { Cloth(el); } catch (e) { /* keep the CSS banner */ } });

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

  /* ------------------------------------------------------------ swipe galleries in cards */
  document.querySelectorAll('[data-swipe]').forEach(function (sw) {
    var track = sw.querySelector('.gx-swipe__track');
    var dots = sw.querySelectorAll('.gx-swipe__dots button');
    if (!track) return;
    var upd = function () {
      var i = Math.round(track.scrollLeft / Math.max(1, track.clientWidth));
      dots.forEach(function (d, k) { d.setAttribute('aria-current', String(k === i)); });
    };
    track.addEventListener('scroll', function () { window.requestAnimationFrame(upd); }, { passive: true });
    dots.forEach(function (d, k) { d.addEventListener('click', function () { track.scrollTo({ left: k * track.clientWidth, behavior: reduce ? 'auto' : 'smooth' }); }); });
    upd();
  });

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
