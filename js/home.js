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
    words.forEach(function (w, i) {
      var o = document.createElement('span'), s = document.createElement('span');
      o.className = 'hw'; o.setAttribute('aria-hidden', 'true'); s.style.setProperty('--i', i); s.textContent = w;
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

  /* ---------- store names: the row changes one name after the other, only while it is on screen ---------- */
  var slots = document.querySelector('.names-slots');
  if (slots) {
    var pool = slots.getAttribute('data-names').split('|'), marks = slots.querySelectorAll('.nm'), seen = false, timer = 0;
    var perRow = function () { return window.matchMedia('(min-width: 900px)').matches ? 5 : 3; };
    var at = perRow();
    var swap = function (el, k) {
      el.classList.add('out');
      setTimeout(function () {
        el.textContent = pool[k]; el.className = 'nm in' + (k % 2 ? '' : ' alt');
        void el.offsetWidth;                       // start the new name above, then let it settle
        el.classList.remove('in');
      }, 450);
    };
    var turn = function () {
      if (!seen || document.hidden) return;
      var n = perRow();
      for (var i = 0; i < n; i++) (function (i, k) { setTimeout(function () { swap(marks[i], k); }, i * 140); })(i, (at + i) % pool.length);
      at = (at + n) % pool.length;
    };
    new IntersectionObserver(function (en) {
      seen = en[en.length - 1].isIntersecting;
      clearInterval(timer); if (seen) timer = setInterval(turn, 3200);
    }, { threshold: 0.2 }).observe(slots);
  }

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
})();
