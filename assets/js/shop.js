(function () {
  // Mobile drawer
  var menu = document.getElementById('mobileMenu');
  var btn = document.getElementById('menuBtn');
  function openMenu() {
    menu.classList.remove('hidden');
    requestAnimationFrame(function () { menu.classList.add('open'); });
    btn.setAttribute('aria-expanded', 'true');
    document.body.style.overflow = 'hidden';
  }
  function closeMenu() {
    menu.classList.remove('open');
    btn.setAttribute('aria-expanded', 'false');
    document.body.style.overflow = '';
    setTimeout(function () { menu.classList.add('hidden'); }, 250);
  }
  if (menu && btn) {
    btn.addEventListener('click', openMenu);
    menu.querySelectorAll('[data-close]').forEach(function (el) { el.addEventListener('click', closeMenu); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && menu.classList.contains('open')) closeMenu(); });
  }

  // Mobile search toggle
  var st = document.getElementById('searchToggle');
  var ms = document.getElementById('mobileSearch');
  if (st && ms) st.addEventListener('click', function () {
    ms.classList.toggle('hidden');
    if (!ms.classList.contains('hidden')) ms.querySelector('input').focus();
  });

  // Newsletter (demo only)
  var nl = document.getElementById('newsletter');
  if (nl) nl.addEventListener('submit', function (e) {
    e.preventDefault();
    nl.outerHTML = '<p class="text-sm text-emerald-400">Thanks for subscribing!</p>';
  });

  // Auto-dismiss toasts
  setTimeout(function () {
    document.querySelectorAll('.toast').forEach(function (t) {
      t.style.transition = 'opacity .3s'; t.style.opacity = '0';
      setTimeout(function () { t.remove(); }, 300);
    });
  }, 5000);

  // Product gallery thumbnails
  document.querySelectorAll('[data-thumb]').forEach(function (th) {
    th.addEventListener('click', function () {
      var main = document.getElementById('mainImage');
      if (main) main.src = th.dataset.thumb;
      document.querySelectorAll('[data-thumb]').forEach(function (o) { o.classList.remove('ring-2', 'ring-ink'); });
      th.classList.add('ring-2', 'ring-ink');
    });
  });
})();
