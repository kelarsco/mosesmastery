(function () {
  var $ = function (id) { return document.getElementById(id); };
  var eType = $('eType'), eSize = $('eSize'), eDesign = $('eDesign');
  if (!eType) return;

  // One-time build ranges in USD, from published guides (GoodFirms 2025, DesignRush 2025, Shopify 2026).
  var RANGE = {
    small: { f: [500, 2000], a: [2000, 5000], m: [30, 100] },
    mid:   { f: [2000, 10000], a: [5000, 20000], m: [100, 500] },
    large: { f: [10000, 25000], a: [10000, 50000], m: [500, 2500] }
  };
  var DIY = [0, 500]; // theme cost; the rest is your own time
  var DESIGN = { theme: 0, layout: 2, custom: 4 };
  var DESIGN_LABEL = { theme: 'Customized theme', layout: 'Custom layout and sections', custom: 'Fully custom design' };
  var EXTRA = {
    copy:  { w: 0.5, t: 'copywriting' },
    multi: { w: 1,   t: 'multi-language or multi-currency' },
    subs:  { w: 1.5, t: 'subscriptions or bundles' },
    cust:  { w: 2.5, t: 'custom features or integrations' },
    mail:  { w: 0.5, t: 'email flows' },
    seo:   { w: 0.5, t: 'SEO setup and redirects' }
  };
  var MIGRATE = 1.5, MAXP = 12, WINDOW = 0.4;
  var TYPE_LABEL = { new: 'New store', redo: 'Redesign of an existing Shopify store', move: 'Move to Shopify from another platform' };
  var SIZE_LABEL = { small: 'Small (up to about 25 products)', mid: 'Mid-sized (about 25 to 250 products)', large: 'Large (250+ products or complex needs)' };

  function rnd(x) { var s = x < 1000 ? 50 : x < 10000 ? 100 : 500; return Math.round(x / s) * s; }
  function usd(x) { return '$' + Math.round(x).toLocaleString('en-US'); }
  function rg(a) { return usd(a[0]) + ' – ' + usd(a[1]); }
  function pick(r, t) {
    var lo = Math.min(Math.max(t - WINDOW / 2, 0), 1 - WINDOW), hi = lo + WINDOW;
    return [rnd(r[0] + (r[1] - r[0]) * lo), rnd(r[0] + (r[1] - r[0]) * hi)];
  }

  var used = false, last = {};
  function calc() {
    var type = eType.value, size = eSize.value, design = eDesign.value, R = RANGE[size];
    var pts = DESIGN[design] + (type === 'move' ? MIGRATE : 0), drivers = [], extras = [];
    if (DESIGN[design] >= 2) drivers.push([DESIGN[design], DESIGN_LABEL[design].toLowerCase()]);
    if (type === 'move') drivers.push([MIGRATE, 'moving from another platform']);
    document.querySelectorAll('#eExtras input:checked').forEach(function (c) {
      var x = EXTRA[c.value]; if (!x) return;
      pts += x.w; drivers.push([x.w, x.t]); extras.push(x.t);
    });
    var t = Math.min(pts / MAXP, 1);
    var f = pick(R.f, t), a = pick(R.a, t), m = R.m;
    var fy = [f[0] + m[0] * 12, f[1] + m[1] * 12];

    $('oFree').textContent = rg(f);
    $('oFy').textContent = rg(fy);
    $('oMo').textContent = rg(m) + ' a month';
    var rows = [[DIY, 'r1', 'k1'], [f, 'r2', 'k2'], [a, 'r3', 'k3']], max = Math.max(f[1], a[1], DIY[1], 1);
    rows.forEach(function (r) {
      $(r[1]).textContent = rg(r[0]);
      $(r[2]).style.width = Math.max(4, Math.round(r[0][1] / max * 100)) + '%';
    });
    drivers.sort(function (x, y) { return y[0] - x[0]; });
    var top = drivers.slice(0, 3).map(function (d) { return d[1]; });
    var msg = top.length
      ? 'What pushes your price up most: ' + top.join(', ') + '.'
      : 'Your project is on the simple side, so expect the lower end of each range.';
    if (t >= 0.55) msg += ' If budget is tight, launch with a customized theme and add the bigger features after your first sales.';
    $('oWhy').textContent = msg;

    last = {
      project: TYPE_LABEL[type], size: SIZE_LABEL[size], design: DESIGN_LABEL[design], extras: extras,
      diy: DIY, freelancer_studio: f, agency: a, monthly: m, first_year_freelancer_studio: fy
    };
  }
  function onInput() {
    calc();
    if (!used) { used = true; if (window.mmTrack) window.mmTrack('cost_use', {}); }
  }
  [eType, eSize, eDesign].forEach(function (el) { el.addEventListener('change', onInput); });
  document.querySelectorAll('#eExtras input').forEach(function (el) { el.addEventListener('change', onInput); });
  calc();

  var f = $('costLeadForm'), st = $('costStatus');
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    if (f.elements.botcheck && f.elements.botcheck.checked) return;
    var data = {}, fd = new FormData(f);
    fd.forEach(function (v, k) { data[k] = v; });
    delete data.botcheck;
    var lines = [
      'Project: ' + last.project,
      'Size: ' + last.size,
      'Design level: ' + last.design,
      'Extras: ' + (last.extras.length ? last.extras.join(', ') : 'none'),
      'Estimate shown to them, freelancer or small studio: ' + rg(last.freelancer_studio) + ' (agency ' + rg(last.agency) + ', DIY ' + rg(last.diy) + ')',
      'Monthly running costs shown: ' + rg(last.monthly),
      'Current store link: ' + (data.store || 'none given')
    ];
    data.message = lines.join('\n');
    if (window.mmLead) window.mmLead({ source: 'cost-estimator', name: data.name, email: data.email, store: data.store, services: 'Store design & build (cost estimator)', stage: last.project, budget: 'Est. ' + rg(last.freelancer_studio), message: data.message });
    var btn = f.querySelector('button'), label = btn.querySelector('.mm-cta-tx').textContent;
    btn.disabled = true; btn.querySelector('.mm-cta-tx').textContent = 'Sending...'; st.className = 'calc-status'; st.textContent = '';
    fetch('https://api.web3forms.com/submit', { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(data) })
      .then(function (r) { return r.json(); })
      .then(function (j) {
        if (!j.success) throw new Error(j.message || 'fail');
        if (window.mmTrack) window.mmTrack('form_submit', { form: 'cost-estimator' });
        f.innerHTML = '<p class="calc-ok"><strong>Thank you, ' + String(data.name).split(/\s+/)[0].replace(/[<>&"]/g, '') + '.</strong> We will read your scope and email you a fixed quote, or a few questions first, within 2 business days.</p>';
      })
      .catch(function () {
        btn.disabled = false; btn.querySelector('.mm-cta-tx').textContent = label;
        st.className = 'calc-status err'; st.textContent = 'Sorry, that did not send. Please try again, or email mosesdanielmanagement@gmail.com.';
      });
  });
})();
