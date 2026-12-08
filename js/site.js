// Personally Travel: shared behaviour for the homepage and the country pages.
// Nav, itinerary tabs, the trip form and scroll reveal.

// Nav: scrolled state + mobile menu
const nav = document.getElementById('nav');
if (nav) {
  const toggle = nav.querySelector('.nav-toggle');
  const setScrolled = () => nav.classList.toggle('scrolled', scrollY > 40);
  addEventListener('scroll', setScrolled, {passive:true});
  setScrolled();
  toggle.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', open);
  });
  nav.querySelectorAll('.nav-links a').forEach(a => a.addEventListener('click', () => {
    nav.classList.remove('open'); toggle.setAttribute('aria-expanded', false);
  }));
}

// Itinerary tabs
const tabs = [...document.querySelectorAll('.tab')];
function selectTab(tab){
  tabs.forEach(t => {
    const on = t === tab;
    t.setAttribute('aria-selected', on);
    t.tabIndex = on ? 0 : -1;
    const panel = document.getElementById(t.getAttribute('aria-controls'));
    panel.hidden = !on; panel.classList.toggle('active', on);
  });
}
tabs.forEach((t, i) => {
  t.addEventListener('click', () => selectTab(t));
  t.addEventListener('keydown', e => {
    const d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
    if (!d) return;
    const next = tabs[(i + d + tabs.length) % tabs.length];
    selectTab(next); next.focus();
  });
});

// Trip form: destination chips. A country page pre-selects its own country
// (<body data-country="Greece">).
const chips = [...document.querySelectorAll('.chip')];
chips.forEach(c => c.addEventListener('click', () => { c.setAttribute('aria-pressed', c.getAttribute('aria-pressed') !== 'true'); c.parentElement.classList.remove('invalid'); }));
const pageCountry = document.body.dataset.country;
if (pageCountry) {
  const chip = chips.find(c => c.textContent === pageCountry);
  if (chip) chip.setAttribute('aria-pressed', 'true');
}
document.querySelectorAll('#tripForm .input').forEach(f => f.addEventListener('input', () => f.classList.remove('invalid')));

// Trip form → Google Apps Script web app (see form-handler/README.md).
// The script holds the recipient addresses, so they never appear in this page.
const LEAD_ENDPOINT = 'https://script.google.com/macros/s/AKfycbxA5o80MozDiC4fppU1QwzcamRqgQY7e1SeoSZ0DTtUcrELg5BaD9WQRvzBvfx4Z3GmdQ/exec'; // Apps Script web app URL (form-handler/README.md)
const tripForm = document.getElementById('tripForm');
if (tripForm) tripForm.addEventListener('submit', async e => {
  e.preventDefault();
  const form = e.target;
  const name = document.getElementById('name');
  const email = document.getElementById('email');
  const err = document.getElementById('formError');
  const invalidMsg = document.getElementById('formInvalid');
  const chipGroup = document.querySelector('.chips');
  const picked = chips.some(c => c.getAttribute('aria-pressed') === 'true');
  const fields = ['when', 'who', 'name', 'email', 'budget', 'dream'].map(id => document.getElementById(id));
  const bad = fields.filter(f => !f.value.trim() || !f.checkValidity());
  chipGroup.classList.toggle('invalid', !picked);
  fields.forEach(f => f.classList.toggle('invalid', bad.includes(f)));
  if (!picked || bad.length) {
    invalidMsg.hidden = false;
    (picked ? bad[0] : chips[0]).focus();
    return;
  }
  invalidMsg.hidden = true;
  err.hidden = true;

  const data = new URLSearchParams({
    name: name.value.trim(),
    email: email.value.trim(),
    destinations: chips.filter(c => c.getAttribute('aria-pressed') === 'true').map(c => c.textContent).join(', '),
    when: document.getElementById('when').value,
    who: document.getElementById('who').value,
    budget: document.getElementById('budget').value,
    dream: document.getElementById('dream').value.trim(),
    website: document.getElementById('website').value
  });

  const btn = form.querySelector('button[type="submit"]');
  const label = btn.innerHTML;
  let lead = '';
  if (LEAD_ENDPOINT) {
    btn.disabled = true; btn.textContent = 'Sending…';
    try {
      const res = await fetch(LEAD_ENDPOINT, { method: 'POST', body: data });
      const out = await res.json();
      if (!out.ok) throw new Error(out.error || 'failed');
      lead = out.lead || '';
    } catch (_) {
      btn.disabled = false; btn.innerHTML = label;
      err.hidden = false;
      return;
    }
  } else {
    console.warn('LEAD_ENDPOINT is not set: this enquiry was not sent anywhere.');
  }

  document.getElementById('doneTitle').textContent = `Wonderful, ${name.value.trim()} — it's started.`;
  if (lead) { const ref = document.getElementById('leadRef'); ref.textContent = `Your reference: ${lead}`; ref.hidden = false; }
  document.getElementById('formCard').classList.add('sent');
});

// Scroll reveal
const io = new IntersectionObserver(entries => entries.forEach(en => {
  if (en.isIntersecting){ en.target.classList.add('shown'); io.unobserve(en.target); }
}), {threshold:.12, rootMargin:'0px 0px -40px 0px'});
document.querySelectorAll('.reveal').forEach((el, i) => {
  el.style.transitionDelay = (i % 4) * 80 + 'ms';
  io.observe(el);
});
