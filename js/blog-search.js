/* Blog search: filters the article cards on the blog page by title, summary and topic. No data leaves the browser. */
(function () {
  var box = document.getElementById('bl-q'); if (!box) return;
  var cards = [].slice.call(document.querySelectorAll('.bl-grid > .bl-card[data-s]'));
  var chips = [].slice.call(document.querySelectorAll('.bl-chip'));
  var count = document.getElementById('bl-count'), empty = document.getElementById('bl-empty'), clear = document.getElementById('bl-clear');
  var tagNow = '', T = { one: box.getAttribute('data-one') || '1 article', many: box.getAttribute('data-many') || '{n} articles', all: box.getAttribute('data-all') || '{n} articles' };
  function norm(s) { s = String(s || '').toLowerCase(); try { s = s.normalize('NFD').replace(/[\u0300-\u036f]/g, ''); } catch (e) {} return s.replace(/[^a-z0-9$%£€ ]+/g, ' ').replace(/\s+/g, ' ').trim(); }
  cards.forEach(function (c) { c._s = norm(c.getAttribute('data-s')); c._t = c.getAttribute('data-t') || ''; });
  function run() {
    var q = norm(box.value), words = q ? q.split(' ') : [], n = 0;
    cards.forEach(function (c) {
      var ok = (!tagNow || c._t === tagNow) && words.every(function (w) { return c._s.indexOf(w) > -1; });
      c.hidden = !ok; if (ok) { n++; c.classList.add('in'); }
    });
    empty.hidden = n > 0;
    count.textContent = (words.length || tagNow) ? (n === 1 ? T.one : T.many.replace('{n}', n)) : T.all.replace('{n}', cards.length);
    clear.hidden = !(q || tagNow);
    try { var u = new URL(location.href); if (box.value.trim()) u.searchParams.set('q', box.value.trim()); else u.searchParams.delete('q'); history.replaceState(null, '', u); } catch (e) {}
  }
  box.addEventListener('input', run);
  box.form && box.form.addEventListener('submit', function (e) { e.preventDefault(); run(); box.blur(); });
  chips.forEach(function (b) {
    b.addEventListener('click', function () {
      tagNow = b.getAttribute('data-t') === tagNow ? '' : b.getAttribute('data-t');
      chips.forEach(function (x) { x.setAttribute('aria-pressed', x.getAttribute('data-t') === tagNow && tagNow ? 'true' : 'false'); });
      run();
      var top = count.getBoundingClientRect().top + window.pageYOffset - 90;
      try { window.scrollTo({ top: top, behavior: 'smooth' }); } catch (e) { window.scrollTo(0, top); }
    });
  });
  clear.addEventListener('click', function () { box.value = ''; tagNow = ''; chips.forEach(function (x) { x.setAttribute('aria-pressed', 'false'); }); run(); box.focus(); });
  try { var q0 = new URL(location.href).searchParams.get('q'); if (q0) box.value = q0; } catch (e) {}
  run();
})();
