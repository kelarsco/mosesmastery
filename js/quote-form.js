(function () {
  var DE = document.documentElement.lang === 'de';
  var f = document.querySelector('form.qf');
  if (!f) return;
  var panes = [].slice.call(f.querySelectorAll('.qf-pane')), step = 1, N = panes.length;
  var lab = document.getElementById('qfStep'), bar = document.getElementById('qfBar');
  var back = document.getElementById('qfBack'), next = document.getElementById('qfNext'), send = document.getElementById('qfSend');
  var st = document.getElementById('contStatus'), nav = f.querySelector('.qf-nav');
  var touch = !!(window.matchMedia && window.matchMedia('(pointer: coarse)').matches);
  function track(type, meta) { meta.form = 'contact'; if (window.mmTrack) window.mmTrack(type, meta); }
  /* the message sits right under the field it is about, otherwise above the buttons */
  function clear() { st.textContent = ''; st.className = 'cont-status'; if (st.nextElementSibling !== nav) f.insertBefore(st, nav); }
  function fail(why, text, field) {
    clear();
    if (field) { field.closest('.qf-f').appendChild(st); field.setAttribute('aria-invalid', 'true'); field.focus(); }
    st.className = 'cont-status err'; st.textContent = text;
    track('form_error', { step: step, why: why });
    return false;
  }
  function show(n) {
    step = n;
    panes.forEach(function (p, i) { p.classList.toggle('is-on', i + 1 === n); });
    lab.textContent = DE ? 'Schritt ' + n + ' von ' + N : 'Step ' + n + ' of ' + N;
    bar.style.width = (n / N * 100) + '%';
    back.hidden = n === 1; next.hidden = n === N; send.hidden = n !== N;
    clear();
    /* on a phone, focus the heading so the keyboard does not jump up before the visitor has read the step */
    var first = panes[n - 1].querySelector(touch ? 'legend' : 'input:not([type=hidden]),textarea');
    if (n > 1 && first) { try { first.focus({ preventScroll: true }); } catch (_) {} }
    var top = f.getBoundingClientRect().top;
    if (top < 0) window.scrollBy({ top: top - 90, behavior: 'smooth' });
  }
  function ok(n) {
    var p = panes[n - 1];
    if (n === 1) return !!p.querySelector('input:checked') || fail('service', DE ? 'Bitte wählen Sie mindestens eine Option.' : 'Please pick at least one option.');
    var name = f.elements.name, email = f.elements.email;
    name.value = name.value.trim(); email.value = email.value.trim();
    if (!name.value) return fail('name', DE ? 'Bitte geben Sie Ihren Namen ein.' : 'Please enter your name.', name);
    if (!email.value || !email.checkValidity()) return fail('email', DE ? 'Bitte geben Sie eine gültige E-Mail-Adresse ein, zum Beispiel name@beispiel.de.' : 'Please enter a valid email address, for example name@example.com.', email);
    return true;
  }
  f.addEventListener('input', function (e) { if (e.target.removeAttribute) e.target.removeAttribute('aria-invalid'); if (st.textContent) clear(); });
  next.addEventListener('click', function () { if (ok(step)) { track('form_step', { step: step }); show(step + 1); } });
  back.addEventListener('click', function () { show(step - 1); });
  f.addEventListener('keydown', function (e) {
    if (e.key === 'Enter' && e.target.tagName !== 'TEXTAREA' && e.target.tagName !== 'BUTTON' && step < N) { e.preventDefault(); next.click(); }
  });
  /* checks run first; js/sections.js then sends the form and counts it once it has really gone */
  f.addEventListener('submit', function (e) {
    if (!ok(step)) { e.preventDefault(); e.stopImmediatePropagation(); return; }
    var link = f.elements.link, v = link.value.trim(); // "mystore.com" is fine: complete the address for them
    link.value = v && !/^https?:\/\//i.test(v) && /^[^\s\/@]+\.[^\s@]+$/.test(v) ? 'https://' + v : v;
  }, true);
  show(1);
})();
