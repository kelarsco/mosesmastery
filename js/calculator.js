(function () {
  var $ = function (id) { return document.getElementById(id); };
  var vis = $('cVis'), cr = $('cCr'), aov = $('cAov');
  if (!vis) return;
  var fmt = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', maximumFractionDigits: 0 });
  var used = false, last = {};
  function n(el) { var v = parseFloat(el.value); return isFinite(v) && v > 0 ? v : 0; }
  function calc() {
    var V = Math.min(n(vis), 1e8), C = Math.min(n(cr), 100), A = Math.min(n(aov), 1e6);
    var now = V * C / 100 * A;
    var s1 = now * 1.15, s2 = now * 1.30;
    var bench = 2.8, /* top 20% of Shopify stores, Shopify benchmarks Dec 2026 */ target = C < bench ? bench : C * 1.5, hasGap = C < bench;
    var s3 = V * Math.min(target, 100) / 100 * A;
    $('l3').innerHTML = hasGap ? 'Top 20% of stores <em>2.8% conversion</em>' : 'Strong store <em>+50% conversion</em>';
    var rows = [[s1, 'o1', 'b1'], [s2, 'o2', 'b2'], [s3, 'o3', 'b3']];
    var max = Math.max(s3, 1);
    $('oNow').textContent = fmt.format(now);
    rows.forEach(function (r) {
      $(r[1]).textContent = '+' + fmt.format(Math.max(0, r[0] - now)) + '/mo';
      $(r[2]).style.width = Math.max(4, Math.round((r[0] - now) / Math.max(max - now, 1) * 100)) + '%';
    });
    $('oYear').textContent = fmt.format(Math.max(0, (s2 - now) * 12));
    last = { visitors: V, conversion_pct: C, aov: A, monthly_now: Math.round(now), realistic_extra_year: Math.round((s2 - now) * 12) };
    $('lNum').value = JSON.stringify(last);
    var cta = $('calcCta');
    if (cta) {
      cta.hidden = !(used && now > 0);
      var wa = $('calcWa');
      if (wa) wa.href = 'https://wa.me/15818095630?text=' + encodeURIComponent('Hi Moses, we used your revenue checker (' + fmt.format(V).replace('$', '') + ' visitors, ' + C + '% conversion, $' + A + ' order value). Can you review my store?');
    }
  }
  function onInput() {
    if (!used) { used = true; if (window.mmTrack) window.mmTrack('calc_use', { }); }
    calc();
  }
  [vis, cr, aov].forEach(function (el) { el.addEventListener('input', onInput); });
  calc();

  // Another store: rough range from estimated visits and order value
  var xv = $('xVis'), xa = $('xAov'), mine = $('calc'), other = $('calcOther'), tm = $('tabMine'), to = $('tabOther'), usedX = false;
  function calcX() {
    var base = Math.min(n(xv), 1e9) * Math.min(n(xa), 1e6);
    var r = [0.0065, 0.013, 0.028].map(function (c) { return base * c; });
    $('xRange').textContent = fmt.format(r[0]) + ' to ' + fmt.format(r[2]);
    r.forEach(function (v, i) {
      $('x' + (i + 1)).textContent = fmt.format(v) + '/mo';
      $('xb' + (i + 1)).style.width = (base ? Math.round(v / r[2] * 100) : 4) + '%';
    });
  }
  function show(o) {
    mine.hidden = o; other.hidden = !o;
    tm.setAttribute('aria-pressed', String(!o)); to.setAttribute('aria-pressed', String(o));
  }
  tm.addEventListener('click', function () { show(false); });
  to.addEventListener('click', function () { show(true); });
  [xv, xa].forEach(function (el) { el.addEventListener('input', function () {
    if (!usedX) { usedX = true; if (window.mmTrack) window.mmTrack('calc_use', { mode: 'other' }); }
    calcX();
  }); });
  calcX();
  if (location.hash === '#another-store') show(true);

  var cb = $('calcCtaBtn'), cw = $('calcWa');
  if (cb) cb.addEventListener('click', function (e) {
    if (window.mmTrack) window.mmTrack('calc_cta', { via: 'form' });
    var lead = $('calcLead'); if (lead && lead.scrollIntoView) { e.preventDefault(); lead.scrollIntoView({ behavior: 'smooth', block: 'start' }); var nm = lead.querySelector('input[name=name]'); if (nm) setTimeout(function () { nm.focus({ preventScroll: true }); }, 500); }
  });
  if (cw) cw.addEventListener('click', function () { if (window.mmTrack) window.mmTrack('calc_cta', { via: 'whatsapp' }); });

  var f = $('calcLeadForm'), st = $('calcStatus');
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    if (f.elements.botcheck && f.elements.botcheck.checked) return;
    var data = {}, fd = new FormData(f);
    fd.forEach(function (v, k) { data[k] = v; });
    delete data.botcheck;
    if (window.mmLead) window.mmLead({ source: 'calculator', name: data.name, email: data.email, store: data.store, numbers: data.numbers });
    data.message = 'Store: ' + data.store + '\nNumbers: ' + data.numbers;
    var btn = f.querySelector('button'), label = btn.querySelector('.mm-cta-tx').textContent;
    btn.disabled = true; btn.querySelector('.mm-cta-tx').textContent = 'Sending...'; st.className = 'calc-status'; st.textContent = '';
    fetch('https://api.web3forms.com/submit', { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(data) })
      .then(function (r) { return r.json(); })
      .then(function (j) {
        if (!j.success) throw new Error(j.message || 'fail');
        if (window.mmTrack) window.mmTrack('form_submit', { form: 'calculator' });
        f.innerHTML = '<p class="calc-ok"><strong>Thank you, ' + String(data.name).split(/\s+/)[0].replace(/[<>&"]/g, '') + '.</strong> We will review your store and email you the three biggest fixes within 2 business days.</p>';
      })
      .catch(function () {
        btn.disabled = false; btn.querySelector('.mm-cta-tx').textContent = label;
        st.className = 'calc-status err'; st.textContent = 'Sorry, that did not send. Please try again, or email mosesdanielmanagement@gmail.com.';
      });
  });
})();
