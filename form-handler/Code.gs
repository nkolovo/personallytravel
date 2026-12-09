/**
 * Travel Personally: website trip-form handler (Google Apps Script web app).
 *
 * Emails each enquiry to the addresses in the LEAD_RECIPIENTS script property,
 * with subject "Travel Personally Lead #TP-1001" (numbers count up from 1001),
 * and logs it as a row in the "Travel Personally Leads" Google Sheet, with
 * where the visitor came from (ad tags, referring site, landing page).
 * Recipient addresses live only in Script Properties, never in the website or this repo.
 * Setup: see README.md in this folder.
 */

// [email label, form key, sheet column]
const FIELDS = [
  ['Name', 'name', 'Name'],
  ['Email', 'email', 'Email'],
  ['Phone', 'phone', 'Phone'],
  ['Destinations', 'destinations', 'Destinations'],
  ['Arrival date', 'when', 'When'],  // e.g. "14 Jun 2027 (flexible)"
  ['Nights', 'nights', 'Nights'],
  ["Who's going", 'who', "Who's going"],
  ['Budget per person (excl. flights)', 'budget', 'Budget'],
  ['The dream', 'dream', 'The dream'],
];

// Where the visitor came from, sent by js/site.js. "This visit" is the visit
// they enquired on; "first visit" is the first time this browser saw the site.
const SOURCE_FIELDS = [
  'utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content',
  'click_id', 'referrer', 'landing_page', 'form_page',
  'first_utm_source', 'first_utm_medium', 'first_utm_campaign', 'first_utm_term', 'first_utm_content',
  'first_click_id', 'first_referrer', 'first_landing_page', 'first_visit',
];

// Sheet columns for each source field, in SOURCE_FIELDS order.
const SOURCE_HEADERS = [
  'UTM source', 'UTM medium', 'UTM campaign', 'UTM term', 'UTM content', 'Ad click', 'Referrer',
  'Landing page', 'Form page',
  'First UTM source', 'First UTM medium', 'First UTM campaign', 'First UTM term', 'First UTM content',
  'First ad click', 'First referrer', 'First landing page', 'First visit',
];

// Lead sheet columns for a NEW sheet. Status and Notes are for the team to fill in.
// Rows are written by column name, so an existing sheet keeps its order and any
// column it lacks (Phone and Nights, added Dec 2026) is added at the right-hand end.
const SHEET_HEADERS = [
  'Lead #', 'Received', 'Status', 'Source', 'Name', 'Email', 'Phone', 'Destinations', 'When', 'Nights',
  "Who's going", 'Budget', 'The dream',
  'UTM source', 'UTM medium', 'UTM campaign', 'UTM term', 'UTM content', 'Ad click', 'Referrer',
  'Landing page', 'Form page',
  'First UTM source', 'First UTM medium', 'First UTM campaign', 'First UTM term', 'First UTM content',
  'First ad click', 'First referrer', 'First landing page', 'First visit',
  'Notes',
];
const STATUSES = ['New', 'Replied', 'Planning', 'Booked', 'Lost'];

function doPost(e) {
  const p = (e && e.parameter) || {};
  try {
    // Spam trap: real visitors never fill the hidden "website" field.
    if (p.website) return json_({ ok: true });

    const name = clean_(p.name, 100);
    const email = clean_(p.email, 200);
    if (!name || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
      return json_({ ok: false, error: 'invalid' });
    }

    const props = PropertiesService.getScriptProperties();
    const recipients = (props.getProperty('LEAD_RECIPIENTS') || '').trim();
    if (!recipients) throw new Error('LEAD_RECIPIENTS script property is not set');

    const lead = nextLeadNumber_(props);
    const received = new Date();
    const src = {};
    SOURCE_FIELDS.forEach(k => { src[k] = clean_(p[k], 200); });
    const source = sourceLabel_(src);

    // Log to the sheet first, so the lead is kept even if the email fails.
    try {
      const record = { 'Lead #': lead, 'Received': received, 'Status': 'New', 'Source': source };
      FIELDS.forEach(([, key, col]) => { record[col] = clean_(p[key], 2000); });
      SOURCE_FIELDS.forEach((k, i) => { record[SOURCE_HEADERS[i]] = src[k]; });
      logLead_(props, record);
    } catch (sheetErr) {
      console.error('Could not log lead to sheet', sheetErr);
    }

    const lines = FIELDS.map(([label, key]) => `${label}: ${clean_(p[key], 2000) || '(not given)'}`);
    const visit = [
      src.utm_source && `Ad tags: ${[src.utm_source, src.utm_medium, src.utm_campaign].filter(Boolean).join(' / ')}`,
      src.click_id && `Ad click: ${src.click_id}`,
      src.referrer && `Came from: ${src.referrer}`,
      src.landing_page && `Landed on: ${src.landing_page}`,
      src.form_page && `Form sent from: ${src.form_page}`,
      src.first_visit && `First visit: ${src.first_visit}` +
        (src.first_referrer || src.first_utm_source ? ` (from ${src.first_utm_source || src.first_referrer})` : ''),
    ].filter(Boolean);
    const body = [
      `New enquiry from the Travel Personally website.`,
      ``,
      `Lead number: ${lead}`,
      `Received: ${received.toString()}`,
      ``,
      ...lines,
      ``,
      `Source: ${source}`,
      ...visit,
      ``,
      `Reply to this email to answer ${name} directly.`,
    ].join('\n');

    MailApp.sendEmail({
      to: recipients,
      subject: `Travel Personally Lead #${lead}`,
      body: body,
      name: 'Travel Personally Website',
      replyTo: email,
    });

    return json_({ ok: true, lead: lead });
  } catch (err) {
    console.error(err);
    return json_({ ok: false, error: 'server' });
  }
}

/** A short label for where the lead came from, for the sheet's Source column. */
function sourceLabel_(src) {
  if (src.utm_source) return src.utm_medium ? `${src.utm_source} / ${src.utm_medium}` : src.utm_source;
  if (/^(gclid|gbraid|wbraid)$/.test(src.click_id)) return 'google / cpc';
  if (src.click_id === 'fbclid') return 'facebook / instagram';
  if (src.click_id === 'msclkid') return 'bing / cpc';
  if (src.referrer) {
    const host = src.referrer.split('/')[0].replace(/^www\./, '');
    if (/(^|\.)google\./.test(host)) return 'google / organic';
    if (/(^|\.)bing\.com$/.test(host)) return 'bing / organic';
    if (/(^|\.)duckduckgo\.com$/.test(host)) return 'duckduckgo / organic';
    return `${host} / referral`;
  }
  if (src.first_utm_source || src.first_referrer) return `direct (first came from ${src.first_utm_source || src.first_referrer.split('/')[0]})`;
  return 'direct';
}

/** Appends a lead ({column name: value}) to the lead sheet, creating the sheet on first use. */
function logLead_(props, record) {
  const sheet = leadSheet_(props);
  const width = Math.max(sheet.getLastColumn(), 1);
  const headers = sheet.getRange(1, 1, 1, width).getValues()[0].map(String);
  const missing = Object.keys(record).filter(h => !headers.includes(h));
  if (missing.length) {
    sheet.getRange(1, headers.length + 1, 1, missing.length).setValues([missing]).setFontWeight('bold');
    headers.push(...missing);
  }
  // Text starting with = + - @ would run as a formula in Sheets: keep it as text.
  const row = headers.map(h => {
    const v = h in record ? record[h] : '';
    return typeof v === 'string' && /^[=+\-@]/.test(v) ? "'" + v : v;
  });
  sheet.appendRow(row);
  const r = sheet.getLastRow();
  sheet.getRange(r, headers.indexOf('Received') + 1).setNumberFormat('yyyy-mm-dd hh:mm');
}

function leadSheet_(props) {
  const id = props.getProperty('LEAD_SHEET_ID');
  if (id) return SpreadsheetApp.openById(id).getSheets()[0];
  const ss = SpreadsheetApp.create('Travel Personally Leads');
  const sheet = ss.getSheets()[0];
  sheet.setName('Leads');
  sheet.getRange(1, 1, 1, SHEET_HEADERS.length).setValues([SHEET_HEADERS]).setFontWeight('bold');
  sheet.setFrozenRows(1);
  sheet.setFrozenColumns(1);
  const status = SpreadsheetApp.newDataValidation().requireValueInList(STATUSES, true).build();
  sheet.getRange(2, 3, sheet.getMaxRows() - 1, 1).setDataValidation(status);
  props.setProperty('LEAD_SHEET_ID', ss.getId());
  console.log('Created lead sheet: ' + ss.getUrl());
  return sheet;
}

/** Run once from the editor: creates the lead sheet (if needed) and logs its link. */
function setupLeadSheet() {
  const sheet = leadSheet_(PropertiesService.getScriptProperties());
  console.log('Lead sheet: ' + sheet.getParent().getUrl());
}

function nextLeadNumber_(props) {
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const n = Number(props.getProperty('LEAD_COUNTER') || '1000') + 1;
    props.setProperty('LEAD_COUNTER', String(n));
    return `TP-${n}`;
  } finally {
    lock.releaseLock();
  }
}

function clean_(v, max) {
  return String(v || '').trim().slice(0, max);
}

function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}

/** Run once from the editor to check that email sending works. */
function sendTestLead() {
  const res = doPost({ parameter: { name: 'Test', email: 'test@example.com', when: '14 Jun 2027 (flexible)', nights: '10',
    budget: '$4k – $6k', dream: 'Setup test',
    utm_source: 'test', utm_medium: 'setup', landing_page: '/greece/', form_page: '/greece/' } });
  console.log(res.getContent());
}
