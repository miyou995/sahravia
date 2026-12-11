(() => {
  const $ = (sel, root = document) => root.querySelector(sel);

  /* Header shadow once the page scrolls */
  const bar = $('#top-bar');
  const onScroll = () => bar.classList.toggle('solid', scrollY > 40);
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* Mobile menu */
  const nav = $('#nav'), burger = $('#burger');
  const setMenu = open => {
    nav.classList.toggle('open', open);
    document.body.classList.toggle('menu', open);
    burger.setAttribute('aria-expanded', open);
    document.body.style.overflow = open ? 'hidden' : '';
  };
  burger.addEventListener('click', () => setMenu(!nav.classList.contains('open')));
  nav.querySelectorAll('a').forEach(a => a.addEventListener('click', () => setMenu(false)));
  addEventListener('keydown', e => { if (e.key === 'Escape') setMenu(false); });

  /* Reveal on scroll */
  const io = new IntersectionObserver(entries => entries.forEach(en => {
    if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
  }), { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
  document.querySelectorAll('.reveal').forEach(el => io.observe(el));

  /* Enquiry form: only offer the ways and durations that fit the chosen journey.
     The server checks the same rules, so this is a convenience only. */
  const rulesEl = $('#journey-rules');
  const journey = $('#id_journey');
  if (rulesEl && journey) {
    const rules = JSON.parse(rulesEl.textContent);
    const limit = (select, allowed) => {
      [...select.options].forEach(o => { o.disabled = !allowed.includes(o.value); });
      if (select.selectedOptions[0]?.disabled) select.value = allowed[0];
    };
    const apply = () => {
      const r = rules[journey.value];
      if (!r) return;
      limit($('#id_way'), r.ways);
      limit($('#id_duration'), r.durations);
    };
    journey.addEventListener('change', apply);
    apply();
  }
})();
