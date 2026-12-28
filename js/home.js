/* Moses Mastery: home page motion and the services picker. Styles live in css/home.css. */
(function () {
  'use strict';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var each = function (list, fn) { Array.prototype.forEach.call(list, fn); };

  /* ---------- hero headline: one masked span per word ---------- */
  var h1 = document.querySelector('.hero .glass-text');
  if (h1 && !reduce) {
    var words = h1.textContent.trim().split(/\s+/);
    h1.setAttribute('aria-label', words.join(' '));
    h1.textContent = '';
    var lit = 0;
    words.forEach(function (w, i) {
      var o = document.createElement('span'), s = document.createElement('span');
      o.className = 'hw'; o.setAttribute('aria-hidden', 'true'); s.style.setProperty('--i', i); s.textContent = w;
      // the three verbs the agency is about catch the light in turn (English and German headline)
      if (/^(design,|build|grow|gestalten,|bauen|optimieren)$/i.test(w)) { s.className = 'hw-lit'; s.style.setProperty('--n', lit++); }
      o.appendChild(s); h1.appendChild(o); h1.appendChild(document.createTextNode(' '));
    });
  }

  /* ---------- services: tap to open; on wide screens the picture beside the list changes too ---------- */
  var list = document.getElementById('svList');
  if (list) {
    var rows = list.querySelectorAll('.sv'), pics = document.querySelectorAll('.sv-stage img');
    var wide = window.matchMedia('(min-width: 900px)');
    var show = function (n) {
      each(rows, function (r, i) {
        r.classList.toggle('is-on', i === n);
        r.querySelector('.sv-btn').setAttribute('aria-expanded', i === n ? 'true' : 'false');
      });
      if (n >= 0) each(pics, function (p, i) { p.classList.toggle('is-on', i === n); });
    };
    each(rows, function (r, i) {
      r.querySelector('.sv-btn').addEventListener('click', function () {
        var open = r.classList.contains('is-on');
        if (open && wide.matches) return;            // desktop always keeps one service showing
        var top = this.getBoundingClientRect().top;
        show(open ? -1 : i);
        if (open || wide.matches) return;
        // closing a taller row above would push this one off the screen, so hold it in view
        var btn = this;
        setTimeout(function () {
          var now = btn.getBoundingClientRect().top;
          if (now < 70) window.scrollBy({ top: now - Math.min(Math.max(top, 90), 140), behavior: reduce ? 'auto' : 'smooth' });
        }, 360);
      });
    });
  }

  /* ---------- things that play once when they arrive ---------- */
  if (!('IntersectionObserver' in window) || reduce) return;
  each(document.querySelectorAll('.package-list'), function (l) { each(l.children, function (p, k) { p.style.setProperty('--k', window.innerWidth > 860 ? k : 0); }); });
  var once = function (sel, cls, ready, threshold) {
    var els = document.querySelectorAll(sel);
    var io = new IntersectionObserver(function (en) {
      en.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add(cls); io.unobserve(e.target); } });
    }, { threshold: threshold });
    each(els, function (el) { if (ready) el.classList.add(ready); io.observe(el); });
  };
  once('.home .package', 'hm-in', 'hm', 0.15);
  once('.home .mm-cta, .home .mm-foot-btn, .home .btn-row .btn.primary', 'shine', '', 0.9);

  /* =====================================================
     Motion set: 3D mark, the store that builds itself, ribbons, stacking projects, curved dashboards.
     One frame loop runs only while something on screen is still moving.
     ===================================================== */
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var clamp = function (v, a, b) { return v < a ? a : v > b ? b : v; };
  var seg = function (p, a, b) { return clamp((p - a) / (b - a), 0, 1); };      // progress inside one part of the scroll
  var ease = function (t) { return t * t * (3 - 2 * t); };
  var pop = function (t) { var u = t - 1; return t <= 0 ? 0 : 1 + 2.2 * u * u * u + 1.2 * u * u; };   // small overshoot
  var mix = function (a, b, t) { return a + (b - a) * t; };
  var base = $('.home .bld-l-head img');
  base = base ? base.getAttribute('src').replace('logo.webp', 'motion/') : '/asset/motion/';

  // depth comes from stacked copies: dark ones for the edge, the bright one on both faces
  var solid = function (host, depth, n) {
    for (var i = 0; i < n; i++) {
      var im = document.createElement('img'), z = mix(-depth / 2, depth / 2, i / (n - 1));
      im.alt = ''; im.decoding = 'async'; im.src = base + (i === 0 || i === n - 1 ? 'mm-3d.webp' : 'mm-3d-side.webp');
      im.style.transform = 'translateZ(' + z.toFixed(1) + 'px)'; host.appendChild(im);
    }
  };

  var scenes = [], running = false;
  var loop = function () {
    var busy = false;
    scenes.forEach(function (s) { if (s.on && s.step()) busy = true; });
    if (busy) requestAnimationFrame(loop); else running = false;
  };
  var wake = function () { if (!running) { running = true; requestAnimationFrame(loop); } };
  var scene = function (el, step, ready) {
    var s = { on: false, step: step };
    scenes.push(s);
    new IntersectionObserver(function (en) {
      s.on = en[en.length - 1].isIntersecting;
      if (s.on && ready) { ready(); ready = null; }
      if (s.on) wake();
    }, { rootMargin: '20% 0px' }).observe(el);
  };
  window.addEventListener('scroll', wake, { passive: true });
  window.addEventListener('resize', wake);
  // follows the scroll with a little weight; returns true while it is still catching up
  var follow = function () {
    var cur = null, last = 0;
    return function (to) {
      var now = performance.now(), dt = Math.min(now - last, 50); last = now;
      if (cur === null) { cur = to; return { v: cur, busy: true }; }
      cur += (to - cur) * (1 - Math.exp(-dt / 95));
      var busy = Math.abs(to - cur) > .0004; if (!busy) cur = to;
      return { v: cur, busy: busy };
    };
  };

  /* ---------- the store that builds itself ---------- */
  var bld = $('.bld');
  if (bld && window.matchMedia('(min-height: 540px)').matches) {   // a phone held sideways gets the finished store, not the scene
    bld.classList.add('is-live');
    var rig = $('.bld-rig', bld), mark = $('.bld-mark', bld), flood = $('.bld-flood', bld), bH = $('.bld-h', bld), copy = $('.bld-copy', bld);
    var bSteps = bld.querySelectorAll('.bld-steps li'), layers = bld.querySelectorAll('.bld-l'), chips = bld.querySelectorAll('.bld-chip');
    var bars = bld.querySelectorAll('.bld-bars i'), dots = bld.querySelectorAll('.bld-dots i');
    var wires = [], fills = [], bodyEl = $('.bld-body', bld), slabs = bld.querySelectorAll('.bld-slab');
    each(layers, function (l) { wires.push($('.bld-w', l)); fills.push($('.bld-f', l)); });
    // where each part floats before it is put together: sideways, up, toward you (in phone widths), and its turn
    var far = [[-.62, -.12, .5, -14], [.42, -.02, .62, 10], [-.42, .02, .75, -8], [.55, .04, .55, 14], [-.3, .16, 1.05, -10]];
    var small = window.matchMedia('(max-width: 899px)');
    var bf = follow();
    scene(bld, function () {
      var r = bld.getBoundingClientRect(), vh = bld.firstElementChild.offsetHeight;
      var f = bf(clamp(-r.top / (r.height - vh), 0, 1)), p = f.v, w = rig.offsetWidth, k = small.matches ? .6 : .9;
      var intro = ease(seg(p, 0, .16)), arrive = ease(seg(p, .07, .24)), front = ease(seg(p, .66, .84));

      // 1. the mark turns and steps back into the phone
      var ms = mix(1, .1, intro);
      mark.style.transform = 'translate3d(0,' + mix(0, -w * .3, intro).toFixed(1) + 'px,' + mix(120, 0, intro).toFixed(1) + 'px) rotateY(' + (-38 + 400 * seg(p, 0, .17)).toFixed(1) + 'deg) rotateX(' + mix(12, 0, intro).toFixed(1) + 'deg) scale(' + ms.toFixed(3) + ')';
      mark.style.opacity = 1 - seg(p, .13, .17);
      bH.style.opacity = 1 - seg(p, .09, .15);
      bH.style.transform = 'translate3d(0,' + (-60 * seg(p, .04, .15)).toFixed(1) + 'px,0)';

      // 2. the phone: tilted while we design, facing you when it is ready to sell
      rig.style.opacity = seg(p, .08, .15);
      rig.style.transform = 'translate3d(0,' + mix(w * .5, 0, arrive).toFixed(1) + 'px,0) rotateX(' + mix(mix(38, 17, arrive), 0, front).toFixed(2) + 'deg) rotateY(' + mix(mix(-52, mix(-30, 24, seg(p, .2, .62)), arrive), 0, front).toFixed(2) + 'deg) rotateZ(' + mix(4, 0, front).toFixed(2) + 'deg)';
      each(layers, function (l, i) {
        var out = ease(seg(p, .14 + i * .012, .27 + i * .012)), back = ease(seg(p, .46 + i * .022, .54 + i * .022)), e = out * (1 - back), q = far[i];
        l.style.transform = 'translate3d(' + (q[0] * w * e * k).toFixed(1) + 'px,' + (q[1] * w * e).toFixed(1) + 'px,' + (q[2] * w * e * k + 1.5).toFixed(1) + 'px) rotateY(' + (q[3] * e).toFixed(1) + 'deg)';
        wires[i].style.opacity = (1 - seg(p, .375, .42)).toFixed(3); fills[i].style.opacity = seg(p, .4, .45).toFixed(3);
      });
      bodyEl.style.background = 'rgb(' + [20, 19, 18].map(function (c) { return Math.round(mix(c, 255, seg(p, .39, .44))); }).join(',') + ')';

      // 3. the brand gradient floods the screen for "build", then drains away again
      var fl = ease(seg(p, .37, .46)) * (1 - ease(seg(p, .62, .71)));
      flood.style.transform = 'scale(' + (fl * 2.5).toFixed(3) + ')';
      copy.style.color = fl > .3 ? '#111' : '#fff';

      // 4. three words, one at a time
      [[.16, .34], [.4, .6], [.655, 2]].forEach(function (t, i) {
        var a = ease(seg(p, t[0], t[0] + .06)), b = ease(seg(p, t[1], t[1] + .05));
        bSteps[i].style.opacity = (a * (1 - b)).toFixed(3);
        bSteps[i].style.transform = 'translate3d(0,' + (mix(70, 0, a) - 70 * b).toFixed(1) + 'px,0)';
        dots[i].style.setProperty('--f', seg(p, [.16, .39, .66][i], [.39, .66, .95][i]).toFixed(3));
      });

      // 5. it sells
      each(bars, function (b, i) { b.style.transform = 'scaleY(' + ease(seg(p, .7 + i * .028, .82 + i * .028)).toFixed(3) + ')'; });
      each(chips, function (c, i) { var t = seg(p, .78 + i * .045, .86 + i * .045); c.style.opacity = clamp(t * 3, 0, 1); c.style.transform = 'translate3d(0,' + mix(30, 0, ease(t)).toFixed(1) + 'px,0) scale(' + pop(t).toFixed(3) + ')'; });
      return f.busy;
    }, function () { solid(mark, small.matches ? 24 : 34, 18); });
  }

  /* ---------- crossed ribbons ---------- */
  var mqIn = $('.home .mq > .mq-in');
  if (mqIn) {
    var mqBox = mqIn.parentNode, front2 = document.createElement('div'), behind = document.createElement('div');
    front2.className = behind.className = 'mq-band';
    behind.appendChild(mqIn.cloneNode(true)); mqBox.appendChild(behind); mqBox.appendChild(front2); front2.appendChild(mqIn);
    mqBox.classList.add('is-x');
  }

  /* ---------- projects ---------- */
  var work = $('.home .pjs-sec');
  if (work) {
    work.classList.add('is-stack');
    var cards = work.children, narrow = window.matchMedia('(max-width: 799px) and (min-height: 640px)');
    scene(work, function () {
      if (!narrow.matches) return false;
      var tops = Array.prototype.map.call(cards, function (c) { return c.getBoundingClientRect(); });
      each(cards, function (c, i) {
        var next = tops[i + 1], t = next ? clamp(1 - (next.top - 14) / tops[i].height, 0, 1) : 0;
        c.firstElementChild.style.setProperty('--sc', (1 - t * .07).toFixed(4));
      });
      return false;
    });
    if (window.matchMedia('(hover: hover) and (pointer: fine)').matches) each(work.querySelectorAll('.ph-stage'), function (st) {
      st.classList.add('is-tilt');
      st.addEventListener('pointermove', function (e) {
        var r = st.parentNode.getBoundingClientRect();
        st.style.setProperty('--ry', ((e.clientX - r.left) / r.width * 10 - 5).toFixed(2) + 'deg');
        st.style.setProperty('--rx', (4 - (e.clientY - r.top) / st.offsetHeight * 8).toFixed(2) + 'deg');
      });
      st.addEventListener('pointerleave', function () { st.style.setProperty('--rx', '0deg'); st.style.setProperty('--ry', '0deg'); });
    });
  }

  /* ---------- dashboards ---------- */
  var an = $('.home .an-track');
  if (an) {
    an.classList.add('is-curve');
    var curve = function () {
      var W = an.clientWidth, s = an.scrollLeft, items = an.children, x = [], cw = items[0].offsetWidth, i;
      for (i = 0; i < items.length; i++) x[i] = items[i].offsetLeft;
      for (i = 0; i < items.length; i++) {
        var d = (x[i] - x[0] + cw / 2 + (x[0] - an.offsetLeft) - s - W / 2) / (W / 2);
        if (Math.abs(d) > 1.6) continue;
        items[i].style.setProperty('--ay', (-d * 24).toFixed(2) + 'deg');
        items[i].style.setProperty('--az', (-60 + Math.min(d * d, 1.4) * 60).toFixed(1) + 'px');
      }
    };
    var cT = false;
    an.addEventListener('scroll', function () { if (!cT) { cT = true; requestAnimationFrame(function () { cT = false; curve(); }); } }, { passive: true });
    curve();
  }

  /* ---------- final call: the mark turns with the scroll ---------- */
  var cm = $('.home .cta-mark');
  if (cm) {
    var turn = document.createElement('div'), cf = follow(); cm.classList.remove('mm3d'); cm.appendChild(turn);
    scene(cm, function () {
      var r = cm.getBoundingClientRect(), f = cf(clamp(1 - (r.top + r.height / 2) / window.innerHeight, -.2, 1.2));
      turn.style.transform = 'rotateX(' + ((f.v - .5) * -34).toFixed(2) + 'deg) rotateY(' + ((f.v - .5) * 300).toFixed(2) + 'deg)';
      return f.busy;
    }, function () { turn.style.transformStyle = 'preserve-3d'; each([turn], function (t) { solid(t, 22, 10); each(t.children, function (im) { im.style.cssText += ';position:absolute;inset:0;width:100%;height:100%;object-fit:contain'; }); }); });
  }
})();
