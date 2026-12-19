/* Canary Greens Charholi: floor-plan tabs and tap-to-load map */
document.addEventListener('DOMContentLoaded', function () {
  document.documentElement.classList.add('js');

  /* Floor-plan tabs */
  var tabs = document.querySelectorAll('[role="tab"]');
  Array.prototype.forEach.call(tabs, function (t) {
    t.addEventListener('click', function () { select(t); });
    t.addEventListener('keydown', function (e) {
      var list = Array.prototype.slice.call(t.parentNode.querySelectorAll('[role="tab"]')), i = list.indexOf(t);
      if (e.key === 'ArrowRight') { e.preventDefault(); select(list[(i + 1) % list.length], true); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); select(list[(i + list.length - 1) % list.length], true); }
    });
  });
  function select(t, focus) {
    var group = t.parentNode.querySelectorAll('[role="tab"]');
    Array.prototype.forEach.call(group, function (x) {
      var on = x === t;
      x.setAttribute('aria-selected', on ? 'true' : 'false'); x.tabIndex = on ? 0 : -1;
      var p = document.getElementById(x.getAttribute('aria-controls')); if (p) p.hidden = !on;
    });
    if (focus) t.focus();
  }

  /* Hero photo slider */
  (function () {
    var root = document.querySelector('.sk-slider'); if (!root) return;
    var slides = root.querySelectorAll('.sk-slide'), dots = root.querySelectorAll('.sk-dots button'), cur = 0, timer = null;
    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    function show(i) {
      cur = (i + slides.length) % slides.length;
      Array.prototype.forEach.call(slides, function (s, k) { s.classList.toggle('is-on', k === cur); s.setAttribute('aria-hidden', k === cur ? 'false' : 'true'); });
      Array.prototype.forEach.call(dots, function (d, k) { if (k === cur) d.setAttribute('aria-current', 'true'); else d.removeAttribute('aria-current'); });
    }
    function play() { if (reduce || timer) return; timer = setInterval(function () { show(cur + 1); }, 5000); }
    function stop() { clearInterval(timer); timer = null; }
    root.querySelector('.sk-prev').addEventListener('click', function () { show(cur - 1); });
    root.querySelector('.sk-next').addEventListener('click', function () { show(cur + 1); });
    Array.prototype.forEach.call(dots, function (d, k) { d.addEventListener('click', function () { show(k); }); });
    root.addEventListener('mouseenter', stop); root.addEventListener('mouseleave', play);
    root.addEventListener('focusin', stop); root.addEventListener('focusout', play);
    var x0 = null;
    root.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; stop(); }, { passive: true });
    root.addEventListener('touchend', function (e) { if (x0 !== null) { var dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40) show(cur + (dx < 0 ? 1 : -1)); } x0 = null; play(); });
    root.setAttribute('tabindex', '0');
    root.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') show(cur + 1); if (e.key === 'ArrowLeft') show(cur - 1); });
    show(0); play();
  })();

  /* Map loads only when tapped */
  var mb = document.getElementById('mapLoad');
  if (mb) mb.addEventListener('click', function () {
    var box = mb.parentNode, f = document.createElement('iframe');
    f.src = mb.getAttribute('data-src'); f.title = 'Map of Canary Greens, Charholi, Pune'; f.loading = 'lazy';
    f.setAttribute('referrerpolicy', 'no-referrer-when-downgrade'); f.setAttribute('allowfullscreen', '');
    box.innerHTML = ''; box.appendChild(f);
  });
});
