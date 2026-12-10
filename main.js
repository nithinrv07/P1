{
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

/* pause SVG SMIL motion for reduced-motion visitors */
if (reduce) $$('svg').forEach(s => s.pauseAnimations && s.pauseAnimations());

/* page wipe between pages */
document.addEventListener('click', e => {
  const a = e.target.closest('a[href]');
  if (!a || reduce || e.metaKey || e.ctrlKey || e.shiftKey || a.target) return;
  const href = a.getAttribute('href');
  if (!/^[\w-]+\.html(#[\w-]+)?$/.test(href)) return;
  if (href.split('#')[0] === location.pathname.split('/').pop()) return;
  e.preventDefault();
  document.body.classList.add('leaving');
  setTimeout(() => { location.href = href; }, 420);
});
addEventListener('pageshow', e => { if (e.persisted) document.body.classList.remove('leaving'); });

/* scroll reveal and progress bar */
const bar = $('.progress');
const setBar = () => { if (bar) { const h = document.documentElement.scrollHeight - innerHeight; bar.style.setProperty('--p', h > 0 ? Math.min(1, scrollY / h) : 0); } };
addEventListener('scroll', setBar, {passive: true}); addEventListener('resize', setBar); setBar();
if (!reduce && 'IntersectionObserver' in window) {
  document.documentElement.classList.add('js');
  const targets = $$('main .band:not(.hero) h2, main .band:not(.hero) .lead, .head .btn, .card, .steps li, .also, .fbox, .quote, .cta, .cycle, .tabs, form, .masonry .shot');
  const io = new IntersectionObserver(entries => entries.forEach(en => {
    if (en.isIntersecting) { en.target.classList.add('seen'); io.unobserve(en.target); }
  }), {rootMargin: '0px 0px -8% 0px', threshold: 0.12});
  const groups = new Map();
  targets.forEach(el => {
    if (el.closest('.hero') || el.closest('.reveal')) return;
    el.classList.add('reveal');
    const p = el.parentElement, n = groups.get(p) || 0;
    groups.set(p, n + 1);
    el.style.setProperty('--d', Math.min(n, 6) * 110 + 'ms');
    if (el.matches('.split > :first-child')) el.classList.add('from-left');
    else if (el.matches('.split > :last-child')) el.classList.add('from-right');
    else if (el.matches('.cta, .cycle')) el.classList.add('zoom');
    io.observe(el);
  });
}

/* header */
const top = $('.top');
const onScroll = () => top && top.classList.toggle('scrolled', scrollY > 8);
addEventListener('scroll', onScroll, {passive: true}); onScroll();
const menu = $('.menu');
if (menu) menu.addEventListener('click', () => {
  const open = top.classList.toggle('open');
  menu.setAttribute('aria-expanded', open);
});
$$('.links a').forEach(a => a.addEventListener('click', () => top.classList.remove('open')));
$$('.year').forEach(y => y.textContent = new Date().getFullYear());

/* learning cycle: highlight steps in turn, synced to the orbiting marker */
const steps = $$('.cyc li');
const nodes = $$('.node');
if (steps.length) {
  let i = 0;
  const show = n => {
    steps.forEach((s, k) => s.classList.toggle('on', k === n));
    nodes.forEach((s, k) => $('circle', s).setAttribute('fill', k === n ? '#e4aa16' : '#ffffff'));
  };
  show(0);
  if (!reduce) setInterval(() => { i = (i + 1) % steps.length; show(i); }, 2000);
  steps.forEach((s, k) => s.addEventListener('mouseenter', () => { i = k; show(k); }));
}

/* grade-wise syllabus tabs */
const SYL = {
  7: [['Foundations of maths', ['Integers', 'Rational numbers', 'Simple equations', 'Set theory']],
      ['Developing core maths skills', ['Fractions & decimals', 'Ratio & proportion', 'Algebraic expressions', 'Exponents & powers']],
      ['Practical life skills', ['Measurements', 'Comparing quantities', 'Mensuration', 'Statistics', 'Percentage']],
      ['Mastering geometry', ['Lines & angles', 'Solid shapes', 'Properties of triangles', 'Congruence', 'Construction']],
      ['Expanding mathematical thinking', ['Probability', 'Profit & loss', 'Interest', 'Logical reasoning']],
      ['Advanced problem solving', ['Word problems', 'Puzzles', 'Olympiad-type questions']]],
  8: [['Foundations of maths', ['Rational numbers', 'Squares & cubes', 'Square & cube roots', 'Set theory']],
      ['Developing core maths skills', ['Exponents & powers', 'Polynomials', 'Direct & inverse variation']],
      ['Practical life skills', ['Comparing quantities', 'Mensuration', 'Interest', 'Time & work']],
      ['Mastering geometry', ['Lines & angles', 'Quadrilaterals', 'Triangles & circles', 'Graphs']],
      ['Expanding mathematical thinking', ['Linear equations', 'Profit & loss', 'Interest', 'Logical reasoning']],
      ['Advanced problem solving', ['Word problems', 'Puzzles', 'Olympiad-type questions']]],
  9: [['Foundations of maths', ['Real numbers', 'Polynomials', 'Linear equations', 'Sets']],
      ['Developing core maths skills', ['Lines', 'Triangles', 'Coordinate geometry', 'Intro to trigonometry']],
      ['Practical life skills', ['Ratio & proportion', 'Percentages', 'Interest', 'Time & work']],
      ['Mastering geometry', ['Quadrilaterals', 'Circles', 'Area & perimeter', 'Volume of solids']],
      ['Expanding mathematical thinking', ['Sequences & series', 'Linear inequalities', 'Intro to statistics', 'Probability']],
      ['Advanced problem solving', ['Word problems', 'Puzzles', 'Real-life applications', 'Reasoning questions']]],
  10: [['Foundations of maths', ['Real numbers', 'Polynomials', 'Quadratic equations', 'Arithmetic progressions']],
      ['Developing core maths skills', ['Trigonometry', 'Coordinate geometry', 'Circles', 'Constructions']],
      ['Practical life skills', ['Ratio & proportion', 'Statistics', 'Probability', 'Financial mathematics']],
      ['Mastering geometry', ['Triangles', 'Circles', 'Area-related theorems', 'Surface areas & volumes']],
      ['Expanding mathematical thinking', ['Linear equations (in two variables)', 'Quadratic expressions', 'Sequences & series', 'Distributive data']],
      ['Advanced problem solving', ['Word problems', 'Case-based questions', 'Logical reasoning', 'Model-based questions']]],
  11: [['Foundations of maths', ['Sets & functions', 'Trigonometric functions', 'Complex numbers', 'Sequences & series']],
      ['Developing core maths skills', ['Trigonometric identities', 'Quadratic equations', 'Permutations & combinations']],
      ['Practical life skills', ['Binomial theorem', 'Statistics', 'Probability', 'Financial mathematics']],
      ['Mastering geometry', ['Straight lines', 'Conic sections', '3D geometry', 'Vector basics']],
      ['Expanding mathematical thinking', ['Limits & continuity', 'Mathematical induction', 'Basic calculus', 'Data analysis']],
      ['Advanced problem solving', ['Application-based questions', 'Case studies', 'Reasoning & proofs']]],
  12: [['Foundations of maths', ['Relations & functions', 'Inverse trigonometric functions', 'Determinants']],
      ['Developing core maths skills', ['Matrices', 'Vector algebra', 'Linear programming', 'Differential equations']],
      ['Practical life skills', ['Probability', 'Statistics', 'Time series', 'Financial modelling']],
      ['Mastering geometry', ['Three-dimensional geometry', 'Vector geometry', 'Plane equations']],
      ['Expanding mathematical thinking', ['Calculus (differentiation)', 'Calculus (integration)', 'Applications of derivatives & integrals']],
      ['Advanced problem solving', ['Higher-order thinking questions', 'Model & case-based problems', 'Proof-based questions']]]
};
const tabs = $('#gradeTabs'), syl = $('#syllabus');
if (tabs && syl) {
  const render = g => {
    $$('button', tabs).forEach(b => b.setAttribute('aria-selected', b.dataset.g === g));
    syl.innerHTML = SYL[g].map(([h, items], k) =>
      `<article class="card" style="animation-delay:${k * 60}ms"><h3><i></i>${esc(h)}</h3><ul>${items.map(t => `<li>${esc(t)}</li>`).join('')}</ul></article>`).join('');
    $('#sylTitle').textContent = 'Grade ' + g + ' programme';
  };
  tabs.innerHTML = Object.keys(SYL).map(g => `<button type="button" role="tab" id="tab-${g}" data-g="${g}">Grade ${g}</button>`).join('');
  tabs.addEventListener('click', e => { const b = e.target.closest('button'); if (b) render(b.dataset.g); });
  tabs.addEventListener('keydown', e => {
    if (!['ArrowLeft', 'ArrowRight'].includes(e.key)) return;
    const bs = $$('button', tabs), i = bs.findIndex(b => b.getAttribute('aria-selected') === 'true');
    const n = bs[(i + (e.key === 'ArrowRight' ? 1 : bs.length - 1)) % bs.length];
    n.focus(); render(n.dataset.g);
  });
  const hg = (location.hash.match(/^#grade-(\d+)$/) || [])[1];
  render(hg in SYL ? hg : '10');
  if (hg in SYL) $('#syllabus-section').scrollIntoView();
}

/* gallery: filters and lightbox */
const shots = $$('.shot');
if (shots.length) {
  const dlg = $('#lightbox'), img = $('#lbImg'), cap = $('#lbCap');
  let cur = 0;
  const visible = () => shots.filter(s => !s.hidden);
  const open = s => {
    const v = visible(); cur = v.indexOf(s);
    img.src = s.dataset.full; img.alt = $('img', s).alt; cap.textContent = $('span', s).textContent;
    if (!dlg.open) dlg.showModal();
  };
  const step = d => { const v = visible(); open(v[(cur + d + v.length) % v.length]); };
  shots.forEach(s => s.addEventListener('click', () => open(s)));
  $('#lbPrev').addEventListener('click', () => step(-1));
  $('#lbNext').addEventListener('click', () => step(1));
  $('#lbClose').addEventListener('click', () => dlg.close());
  dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
  dlg.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') step(-1); if (e.key === 'ArrowRight') step(1); });
  $$('.filters button').forEach(b => b.addEventListener('click', () => {
    $$('.filters button').forEach(x => x.setAttribute('aria-selected', x === b));
    shots.forEach(s => { s.hidden = b.dataset.f !== 'all' && s.dataset.cat !== b.dataset.f; });
  }));
}

/* enquiry form */
const form = $('#enquiry');
if (form) {
  const KEY = 'caliber-enquiry-draft';
  const rules = {
    student: v => v.trim().length > 1 || 'Please enter the student’s name.',
    grade: v => !!v || 'Please choose the class.',
    parent: v => v.trim().length > 1 || 'Please enter a parent’s name.',
    mobile: v => /^(\+?91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}$/.test(v.trim()) || 'Enter a 10-digit mobile number, for example 93448 47179.',
    email: v => !v.trim() || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.trim()) || 'This email looks incomplete, for example name@gmail.com.'
  };
  const check = (el) => {
    const r = rules[el.name]; if (!r) return true;
    const res = r(el.value), box = el.closest('.f'), msg = $('.err', box);
    box.classList.toggle('bad', res !== true);
    msg.textContent = res === true ? '' : res;
    return res === true;
  };
  $$('input,select,textarea', form).forEach(el => {
    el.addEventListener('blur', () => check(el));
    el.addEventListener('input', () => { if (el.closest('.f')?.classList.contains('bad')) check(el); save(); });
    el.addEventListener('change', save);
  });
  function data() {
    const d = Object.fromEntries(new FormData(form));
    d.subjects = new FormData(form).getAll('subjects');
    return d;
  }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(data())); } catch (e) {} }
  try {
    const d = JSON.parse(localStorage.getItem(KEY) || 'null');
    if (d) Object.entries(d).forEach(([k, v]) => {
      if (k === 'subjects') $$('input[name=subjects]', form).forEach(c => c.checked = v.includes(c.value));
      else if (form.elements[k]) form.elements[k].value = v;
    });
  } catch (e) {}
  form.addEventListener('submit', e => {
    e.preventDefault();
    const ok = Object.keys(rules).map(n => check(form.elements[n])).every(Boolean);
    if (!ok) { $('.bad input,.bad select', form)?.focus(); return; }
    const d = data();
    const text = [
      'New enquiry for Caliber Education',
      'Student: ' + d.student,
      'Class: ' + d.grade,
      d.school && 'School: ' + d.school,
      'Tutoring for: ' + (d.subjects.length ? d.subjects.join(', ') : 'Mathematics'),
      'Parent: ' + d.parent,
      'Mobile: ' + d.mobile,
      d.email && 'Email: ' + d.email,
      d.message && 'Message: ' + d.message
    ].filter(Boolean).join('\n');
    $('#summary').textContent = text;
    $('#waLink').href = 'https://wa.me/918056001503?text=' + encodeURIComponent(text);
    $('#mailLink').href = 'mailto:caliber4edu@gmail.com?subject=' + encodeURIComponent('Enquiry: ' + d.student + ', ' + d.grade) + '&body=' + encodeURIComponent(text);
    const done = $('#done'); done.classList.add('show'); done.scrollIntoView({behavior: reduce ? 'auto' : 'smooth', block: 'center'});
  });
  $('#copyBtn').addEventListener('click', async () => {
    const b = $('#copyBtn');
    try { await navigator.clipboard.writeText($('#summary').textContent); b.textContent = 'Copied'; }
    catch (e) { b.textContent = 'Select the text above to copy'; }
    setTimeout(() => b.textContent = 'Copy enquiry', 2200);
  });
  $('#resetBtn').addEventListener('click', () => {
    form.reset(); $$('.f', form).forEach(f => { f.classList.remove('bad'); $('.err', f).textContent = ''; });
    $('#done').classList.remove('show'); try { localStorage.removeItem(KEY); } catch (e) {}
  });
}
}
