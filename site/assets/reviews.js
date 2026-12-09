/* Real traveller reviews from the Viator API (via our Worker /api/viator/reviews), same approach as amalficoastboatguide.
   Shown under each Viator tour: "★ 4.9 (584 reviews) · Reviews from Viator"; hover (or tap on phones) opens 2 real reviews.
   Loaded by JS only and served from /api/ (blocked in robots.txt, X-Robots-Tag: noindex), as Viator requires.
   Nothing is shown if the API returns nothing: no made-up or fallback reviews. */
(function () {
  if (!window.fetch || !document.querySelector) return;
  var lang = (document.documentElement.lang || 'en').slice(0, 2);
  var RT = {
    en: { n: 'reviews', h: 'Traveller reviews of', all: 'Read all reviews', tr: 'Translated', src: 'Reviews from', lbl: 'Show traveller reviews' },
    es: { n: 'opiniones', h: 'Opiniones de viajeros sobre', all: 'Leer todas las opiniones', tr: 'Traducida', src: 'Opiniones de', lbl: 'Ver opiniones de viajeros' },
    de: { n: 'Bewertungen', h: 'Bewertungen von Reisenden zu', all: 'Alle Bewertungen lesen', tr: 'Übersetzt', src: 'Bewertungen von', lbl: 'Bewertungen von Reisenden anzeigen' }
  };
  var T = RT[lang] || RT.en, loc = document.documentElement.lang || 'en';
  var PN = { VIATOR: 'Viator', TRIPADVISOR: 'Tripadvisor' };
  var req = {};
  var get = function (code) {
    if (!req[code]) req[code] = fetch('/api/viator/reviews?code=' + encodeURIComponent(code) + '&lang=' + (RT[lang] ? lang : 'en'))
      .then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; });
    return req[code];
  };
  var mk = function (tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; };
  var stars = function (r) { var e = mk('span', 'rv-stars'); e.setAttribute('aria-label', r + '/5'); var n = Math.round(r); e.textContent = '★★★★★'.slice(0, n) + '☆☆☆☆☆'.slice(0, 5 - n); return e; };
  var fine = window.matchMedia && matchMedia('(hover:hover) and (pointer:fine)').matches;
  var openEl = null, timer = null;

  function place(el) {
    var pop = el._pop, b = el.querySelector('.rv-sum').getBoundingClientRect();
    var w = Math.min(340, document.documentElement.clientWidth - 24);
    pop.style.width = w + 'px';
    var left = Math.max(12, Math.min(b.left, document.documentElement.clientWidth - w - 12));
    pop.style.left = (left + window.scrollX) + 'px';
    pop.style.top = (b.bottom + window.scrollY + 8) + 'px';
  }
  function close() { if (openEl) { openEl._pop.hidden = true; openEl.querySelector('.rv-sum').setAttribute('aria-expanded', 'false'); openEl = null; } }
  function open(el) { if (openEl && openEl !== el) close(); openEl = el; el._pop.hidden = false; place(el); el.querySelector('.rv-sum').setAttribute('aria-expanded', 'true'); }

  function build(el) {
    get(el.dataset.rvcode).then(function (d) {
      var p = d && d.product;
      if (!p || !p.count || !p.rating) return;
      var href = el.dataset.href || '';
      var prov = (p.providers || ['VIATOR']).map(function (x) { return PN[x] || x; }).join(', ');
      var b = mk('span', 'rv-sum'); b.setAttribute('role', 'button'); b.tabIndex = 0;
      b.setAttribute('aria-expanded', 'false'); b.setAttribute('aria-label', T.lbl); b.setAttribute('data-nosnippet', '');
      b.appendChild(mk('span', 'rv-star', '★')); b.appendChild(mk('strong', null, p.rating.toFixed(1)));
      b.appendChild(mk('span', null, ' (' + p.count.toLocaleString(loc) + ' ' + T.n + ')'));
      b.appendChild(mk('small', 'rv-prov', T.src + ' ' + prov));
      var pop = mk('div', 'rv-pop'); pop.hidden = true; pop.setAttribute('data-nosnippet', ''); pop.setAttribute('role', 'dialog');
      pop.setAttribute('aria-label', T.h + ' ' + p.title);
      var hd = mk('p', 'rv-h'); hd.appendChild(document.createTextNode(T.h + ' '));
      var ta = mk('a', null, p.title); ta.href = href; ta.target = '_blank'; ta.rel = 'sponsored nofollow noopener'; hd.appendChild(ta); pop.appendChild(hd);
      var sm = mk('p', 'rv-score'); sm.appendChild(stars(p.rating)); sm.appendChild(mk('strong', null, ' ' + p.rating.toFixed(1) + '/5'));
      sm.appendChild(mk('span', null, ' · ' + p.count.toLocaleString(loc) + ' ' + T.n)); pop.appendChild(sm);
      (d.reviews || []).slice(0, 2).forEach(function (r) {
        var q = mk('blockquote', 'rv-item'), top = mk('p', 'rv-top'); top.appendChild(stars(r.rating));
        if (r.title) top.appendChild(mk('strong', null, ' ' + r.title)); q.appendChild(top);
        q.appendChild(mk('p', 'rv-text', r.text));
        var dt = ''; try { if (r.date) dt = new Date(r.date + 'T12:00:00Z').toLocaleDateString(loc, { month: 'short', year: 'numeric' }); } catch (e) {}
        q.appendChild(mk('p', 'rv-who', [r.name, dt, PN[r.provider] || r.provider, r.translated ? T.tr : ''].filter(Boolean).join(' · ')));
        pop.appendChild(q);
      });
      var ft = mk('p', 'rv-ft');
      if (href) { var al = mk('a', 'rv-all', T.all + ' →'); al.href = href; al.target = '_blank'; al.rel = 'sponsored nofollow noopener'; ft.appendChild(al); }
      ft.appendChild(mk('span', 'rv-src', T.src + ' ' + prov)); pop.appendChild(ft);
      el.appendChild(b); document.body.appendChild(pop); el._pop = pop; el.classList.add('has-rv');
      var toggle = function (e) { e.preventDefault(); e.stopPropagation(); if (openEl === el) close(); else open(el); };
      b.addEventListener('click', toggle);
      b.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') toggle(e); });
      pop.addEventListener('click', function (e) { e.stopPropagation(); });
      if (fine) {
        var enter = function () { clearTimeout(timer); open(el); };
        var leave = function () { timer = setTimeout(function () { if (openEl === el) close(); }, 250); };
        b.addEventListener('mouseenter', enter); b.addEventListener('mouseleave', leave);
        pop.addEventListener('mouseenter', enter); pop.addEventListener('mouseleave', leave);
      }
    });
  }
  function start() {
    var els = [].slice.call(document.querySelectorAll('[data-rvcode]'));
    if (!els.length) return;
    document.addEventListener('click', function () { close(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
    window.addEventListener('resize', function () { if (openEl) place(openEl); });
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { io.unobserve(e.target); build(e.target); } }); }, { rootMargin: '300px' });
      els.forEach(function (el) { io.observe(el); });
    } else { els.forEach(build); }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
