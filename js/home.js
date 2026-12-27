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
  /* the photo starts clipped away, so watch the row that holds it */
  var fi = document.querySelector('.home .founder-img');
  if (fi) {
    fi.classList.add('hm');
    var fo = new IntersectionObserver(function (en) { if (en[0].isIntersecting) { fi.classList.add('hm-in'); fo.disconnect(); } }, { rootMargin: '0px 0px -25% 0px' });
    fo.observe(window.innerWidth > 720 ? fi.parentNode : fi);
  }
})();
