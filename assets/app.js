/* Skrip situs fahmiwirp — tanpa dependensi eksternal. Dimuat dengan `defer`. */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var root = document.documentElement;
  var reduce = !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);

  /* Loader: sembunyikan segera setelah DOM siap (CSS punya cadangan otomatis) */
  var loader = $('#loader');
  if (loader) setTimeout(function () { loader.classList.add('off'); }, 150);

  /* Toast sederhana */
  var toastTimer;
  function toast(msg) {
    var el = $('#toast');
    if (!el) return;
    el.textContent = msg;
    el.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { el.classList.remove('show'); }, 2200);
  }

  /* Tema (kelas awal diset oleh skrip kecil di <head>) */
  var themeBtn = $('#theme');
  if (themeBtn) {
    themeBtn.setAttribute('aria-pressed', root.classList.contains('dark') ? 'true' : 'false');
    themeBtn.addEventListener('click', function () {
      var dark = root.classList.toggle('dark');
      themeBtn.setAttribute('aria-pressed', dark ? 'true' : 'false');
      try { localStorage.setItem('theme', dark ? 'dark' : 'light'); } catch (e) {}
      toast(dark ? 'Mode gelap aktif' : 'Mode terang aktif');
    });
  }

  /* Menu mobile */
  var menu = $('#menu'), links = $('#nav-links');
  if (menu && links) {
    var setMenu = function (open) {
      links.classList.toggle('open', open);
      menu.setAttribute('aria-expanded', open ? 'true' : 'false');
    };
    menu.addEventListener('click', function () { setMenu(!links.classList.contains('open')); });
    $$('a', links).forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && links.classList.contains('open')) { setMenu(false); menu.focus(); }
    });
  }

  /* Animasi muncul saat di-scroll */
  var rv = $$('.rv');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (x) {
        if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); }
      });
    }, { threshold: 0.12 });
    rv.forEach(function (el) { io.observe(el); });
  } else {
    rv.forEach(function (el) { el.classList.add('in'); });
  }

  /* Transisi antar halaman (dilewati bila gerak dikurangi) */
  $$('a[data-t]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (reduce || e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
      e.preventDefault();
      document.body.classList.add('leaving');
      setTimeout(function () { location.href = a.href; }, 230);
    });
  });
  window.addEventListener('pageshow', function () { document.body.classList.remove('leaving'); });

  /* Efek mengetik di hero */
  var ty = $('#typing');
  if (ty) {
    var words = ['Web Developer', 'Pawn / SA-MP Developer', 'Project Coordinator'];
    if (reduce) {
      ty.textContent = words.join(' / ');
    } else {
      var i = 0, j = 0, del = false;
      (function tick() {
        var s = words[i];
        ty.textContent = s.slice(0, j);
        if (!del && j++ === s.length) { del = true; return setTimeout(tick, 1400); }
        if (del && j-- === 0) { del = false; i = (i + 1) % words.length; }
        setTimeout(tick, del ? 40 : 80);
      })();
    }
  }

  /* Tombol CV */
  var cv = $('#cv');
  if (cv) cv.addEventListener('click', function () { toast('CV sedang diunduh'); });

  /* Form kontak -> WhatsApp */
  var form = $('#wa');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var nm = $('#nm'), ms = $('#ms'), out = $('#fm');
      var n = nm.value.trim(), m = ms.value.trim();
      if (!n || !m) {
        out.textContent = 'Nama dan pesan wajib diisi.';
        (!n ? nm : ms).focus();
        return;
      }
      out.textContent = '';
      var url = 'https://wa.me/6283803770518?text=' + encodeURIComponent('Halo Fahmi, saya ' + n + '.\n' + m);
      var w = window.open(url, '_blank', 'noopener');
      if (!w) location.href = url;
      toast('Membuka WhatsApp');
    });
  }

  /* Aktivitas GitHub (cache 10 menit di sessionStorage agar hemat limit API) */
  var gh = $('#gh-data');
  if (gh) {
    var U = 'FAHMIWIRP', CACHE = 'gh:' + U, TTL = 600000;
    var COLORS = ['#444e64', '#7a8aa8', '#c9a66b', '#a3b0c8', '#8a7a5c', '#5d6f94'];
    var esc = function (s) {
      return String(s).replace(/[&<>"']/g, function (c) {
        return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
      });
    };
    var render = function (rs) {
      rs = rs.filter(function (r) { return !r.fork; });
      var L = {};
      rs.forEach(function (r) { if (r.language) L[r.language] = (L[r.language] || 0) + 1; });
      var total = Object.keys(L).reduce(function (a, k) { return a + L[k]; }, 0) || 1;
      var cards = rs.slice(0, 6).map(function (r) {
        return '<a href="' + esc(r.html_url) + '" target="_blank" rel="noopener"><b>' + esc(r.name) + '</b>' +
          (esc(r.description || '') || '—') + '<br><small>' + esc(r.language || '') + ' · ' + (+r.stargazers_count || 0) + ' bintang</small></a>';
      }).join('');
      var bar = Object.keys(L).map(function (k, idx) {
        return '<i style="width:' + (L[k] / total * 100) + '%;background:' + COLORS[idx % COLORS.length] + '" title="' + esc(k) + '"></i>';
      }).join('');
      var chips = Object.keys(L).map(function (k) { return '<span class="chip">' + esc(k) + '</span>'; }).join('');
      gh.innerHTML = '<div class="rp">' + cards + '</div><div class="lang">' + bar + '</div><div class="chips">' + chips + '</div>' +
        '<p style="margin-top:16px"><img alt="Grafik kontribusi GitHub" loading="lazy" style="max-width:100%" src="https://ghchart.rshah.org/444e64/' + U + '"></p>';
      gh.removeAttribute('aria-busy');
    };
    var fail = function () {
      gh.innerHTML = '<p>Data GitHub tidak dapat dimuat saat ini. <a href="https://github.com/' + U + '">Buka profil GitHub</a>.</p>';
      gh.removeAttribute('aria-busy');
    };
    var cached = null;
    try { cached = JSON.parse(sessionStorage.getItem(CACHE) || 'null'); } catch (e) {}
    if (cached && Date.now() - cached.t < TTL) {
      render(cached.d);
    } else {
      gh.setAttribute('aria-busy', 'true');
      fetch('https://api.github.com/users/' + U + '/repos?per_page=100&sort=pushed')
        .then(function (r) { if (!r.ok) throw new Error('http ' + r.status); return r.json(); })
        .then(function (rs) {
          try { sessionStorage.setItem(CACHE, JSON.stringify({ t: Date.now(), d: rs })); } catch (e) {}
          render(rs);
        })
        .catch(fail);
    }
  }

  /* Galeri guru tamu: tidak berputar otomatis bila gerak dikurangi, jeda saat hover/fokus,
     dan berhenti permanen setelah pengunjung menggeser sendiri */
  (function () {
    var gallery = $('.gt-gallery'), track = $('.gt-slides');
    var slides = $$('.gt-slide'), dots = $$('.gt-dot');
    if (!gallery || !track || slides.length < 2) return;
    var cur = 0, stopped = reduce;
    function go(idx, byUser) {
      cur = (idx + slides.length) % slides.length;
      track.style.transform = 'translateX(-' + (cur * 100) + '%)';
      slides.forEach(function (s, k) {
        s.classList.toggle('active', k === cur);
        s.setAttribute('aria-hidden', k === cur ? 'false' : 'true');
      });
      dots.forEach(function (d, k) {
        d.classList.toggle('active', k === cur);
        if (k === cur) d.setAttribute('aria-current', 'true'); else d.removeAttribute('aria-current');
      });
      if (byUser) stopped = true;
    }
    var prev = $('#gt-prev'), next = $('#gt-next');
    if (prev) prev.addEventListener('click', function () { go(cur - 1, true); });
    if (next) next.addEventListener('click', function () { go(cur + 1, true); });
    dots.forEach(function (d) {
      d.addEventListener('click', function () { go(+d.dataset.idx, true); });
    });
    go(0, false);
    setInterval(function () {
      if (stopped || document.hidden) return;
      if (gallery.matches(':hover') || gallery.contains(document.activeElement)) return;
      go(cur + 1, false);
    }, 5000);
  })();
})();
