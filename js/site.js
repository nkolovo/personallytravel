// Travel Personally: shared behaviour for the homepage and the country pages.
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
  // Destinations dropdown: click/tap toggles it (hover also opens it on desktop)
  const dd = nav.querySelector('.nav-dd');
  if (dd) {
    const btn = dd.querySelector('.nav-dd-btn');
    const setDd = open => { dd.classList.toggle('open', open); btn.setAttribute('aria-expanded', open); };
    btn.addEventListener('click', e => { e.stopPropagation(); setDd(!dd.classList.contains('open')); });
    document.addEventListener('click', e => { if (!dd.contains(e.target)) setDd(false); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && dd.classList.contains('open')) { setDd(false); btn.focus(); } });
  }
  nav.querySelectorAll('.nav-links a').forEach(a => a.addEventListener('click', () => {
    nav.classList.remove('open'); toggle.setAttribute('aria-expanded', false);
  }));
}

// Itinerary tabs. A day panel with data-photo swaps the photo at the top of the
// itinerary to that day's highlight (cross-fade); a photo that fails to load
// leaves the previous one in place.
const tabs = [...document.querySelectorAll('.tab')];
const cover = document.querySelector('.doc-cover');
const coverImg = cover && cover.querySelector('img');
let coverToken = 0;
function showDayPhoto(panel){
  if (!coverImg || !panel.dataset.photo) return;
  const src = panel.dataset.photo;
  if (coverImg.getAttribute('src') === src) return;
  const token = ++coverToken;
  const next = new Image();
  next.onload = () => {
    if (token !== coverToken) return;
    cover.classList.add('swapping');
    setTimeout(() => {
      if (token !== coverToken) return;
      coverImg.src = src; coverImg.alt = panel.dataset.alt || '';
      cover.classList.remove('swapping');
    }, 220);
  };
  next.src = src;
}
function selectTab(tab){
  tabs.forEach(t => {
    const on = t === tab;
    t.setAttribute('aria-selected', on);
    t.tabIndex = on ? 0 : -1;
    const panel = document.getElementById(t.getAttribute('aria-controls'));
    panel.hidden = !on; panel.classList.toggle('active', on);
    if (on) showDayPhoto(panel);
  });
}
// Warm the other days' photos once the itinerary scrolls into view.
if (cover && 'IntersectionObserver' in window) {
  const io = new IntersectionObserver(es => {
    if (!es.some(e => e.isIntersecting)) return;
    io.disconnect();
    document.querySelectorAll('.day[data-photo]').forEach(p => { new Image().src = p.dataset.photo; });
  }, {rootMargin: '300px'});
  io.observe(cover);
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

// Arrival date: no dates in the past; "My dates are flexible" makes the date optional.
const arrival = document.getElementById('arrival');
const flexible = document.getElementById('flexible');
if (arrival) {
  const d = new Date(); d.setMinutes(d.getMinutes() - d.getTimezoneOffset());
  arrival.min = d.toISOString().slice(0, 10);
  flexible.addEventListener('change', () => { arrival.required = !flexible.checked; arrival.classList.remove('invalid'); });
}
// "14 Jun 2027", "14 Jun 2027 (flexible)" or "Flexible, no dates yet"
function arrivalText() {
  const v = arrival.value;
  const date = v ? new Date(v + 'T12:00:00').toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' }) : '';
  if (!flexible.checked) return date;
  return date ? `${date} (flexible)` : 'Flexible, no dates yet';
}

// Lead source tracking. Remembers where a visitor came from, so each enquiry
// says which channel brought it: ad tags (utm_* parameters), ad click ids,
// the referring site, and the first page they landed on.
// First touch is kept for 90 days in this browser; the current visit is kept
// for the session. No personal data is stored.
const SOURCE_KEYS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content'];
const CLICK_IDS = ['gclid', 'gbraid', 'wbraid', 'fbclid', 'msclkid'];
function readTouch() {
  const q = new URLSearchParams(location.search);
  const touch = {};
  SOURCE_KEYS.forEach(k => { if (q.get(k)) touch[k] = q.get(k).slice(0, 100); });
  const click = CLICK_IDS.find(k => q.get(k));
  if (click) touch.click_id = click;
  let ref = '';
  try {
    const r = document.referrer && new URL(document.referrer);
    if (r && r.hostname !== location.hostname) ref = (r.hostname + r.pathname).slice(0, 200);
  } catch (_) {}
  if (ref) touch.referrer = ref;
  touch.landing_page = location.pathname;
  touch.date = new Date().toISOString().slice(0, 10);
  return touch;
}
const isNewSource = t => Object.keys(t).some(k => k !== 'landing_page' && k !== 'date');
function store(area, key, value) { try { area.setItem(key, JSON.stringify(value)); } catch (_) {} }
function load(area, key) { try { return JSON.parse(area.getItem(key) || 'null'); } catch (_) { return null; } }
(() => {
  const now = readTouch();
  const first = load(localStorage, 'pt_first_touch');
  const age = first ? (Date.now() - Date.parse(first.date)) / 864e5 : Infinity;
  if (!first || age > 90) store(localStorage, 'pt_first_touch', now);
  // Current visit: the first page of this session, or a new ad/referral click mid-session.
  if (!load(sessionStorage, 'pt_visit') || isNewSource(now)) store(sessionStorage, 'pt_visit', now);
})();
function sourceFields() {
  const first = load(localStorage, 'pt_first_touch') || {};
  const visit = load(sessionStorage, 'pt_visit') || {};
  const out = { form_page: location.pathname };
  [...SOURCE_KEYS, 'click_id', 'referrer', 'landing_page'].forEach(k => {
    if (visit[k]) out[k] = visit[k];
    if (first[k]) out['first_' + k] = first[k];
  });
  if (first.date) out.first_visit = first.date;
  return out;
}

// Trip form → Google Apps Script web app (see form-handler/README.md).
// The script holds the recipient addresses, so they never appear in this page.
const LEAD_ENDPOINT = 'https://script.google.com/macros/s/AKfycbwUOmHGxKNnG2H1xtlKrSXOoztCXtkdBgkPbxzFUOX8361ZrukFQw7rzYZJ9D8uGBw2NA/exec'; // Apps Script web app URL (form-handler/README.md)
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
  const fields = ['arrival', 'nights', 'who', 'phone', 'name', 'email', 'budget', 'dream'].map(id => document.getElementById(id));
  const bad = fields.filter(f => (f.required && !f.value.trim()) || !f.checkValidity());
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
    when: arrivalText(),
    arrival: arrival.value,
    flexible: flexible.checked ? 'Yes' : 'No',
    nights: document.getElementById('nights').value.trim() || 'Not sure yet',
    who: document.getElementById('who').value,
    phone: document.getElementById('phone').value.trim(),
    budget: document.getElementById('budget').value,
    dream: document.getElementById('dream').value.trim(),
    website: document.getElementById('website').value,
    ...sourceFields()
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

// Country story: show the first chapters, the rest behind "Keep reading".
// Without JS the whole story shows.
const storyBtn = document.querySelector('.story-toggle button');
if (storyBtn) {
  const story = storyBtn.closest('.c-story');
  story.classList.add('collapsed');
  storyBtn.setAttribute('aria-expanded', 'false');
  storyBtn.addEventListener('click', () => {
    story.classList.remove('collapsed');
    storyBtn.setAttribute('aria-expanded', 'true');
    const first = story.querySelector('.story-more .chapter h2');
    if (first) { first.setAttribute('tabindex', '-1'); first.focus({preventScroll: true}); }
  });
}

// Scroll reveal
const io = new IntersectionObserver(entries => entries.forEach(en => {
  if (en.isIntersecting){ en.target.classList.add('shown'); io.unobserve(en.target); }
}), {threshold:.12, rootMargin:'0px 0px -40px 0px'});
document.querySelectorAll('.reveal').forEach((el, i) => {
  el.style.transitionDelay = (i % 4) * 80 + 'ms';
  io.observe(el);
});

// Country hero video (build_pages.py hero_media). Loads the portrait crop on tall
// screens and the 1080p one on wide screens, fades in once it plays, and skips the
// video for prefers-reduced-motion or Save-Data (the still frame stays).
const heroVideo = document.querySelector('.c-hero-video');
if (heroVideo) {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const saveData = navigator.connection && navigator.connection.saveData;
  if (!reduce && !saveData) {
    const tall = matchMedia('(max-aspect-ratio: 1/1)').matches;
    const btn = document.querySelector('.c-hero-pause');
    heroVideo.src = tall ? heroVideo.dataset.srcPortrait : heroVideo.dataset.src;
    heroVideo.addEventListener('playing', () => { heroVideo.classList.add('on'); if (btn) btn.hidden = false; }, {once:true});
    heroVideo.play().catch(() => {});
    if (btn) btn.addEventListener('click', () => {
      const pause = !heroVideo.paused;
      pause ? heroVideo.pause() : heroVideo.play().catch(() => {});
      btn.classList.toggle('paused', pause);
      btn.setAttribute('aria-label', (pause ? 'Play' : 'Pause') + ' background video');
    });
  }
}
