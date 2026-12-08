/**
 * Personally Travel: website trip-form handler (Google Apps Script web app).
 *
 * Emails each enquiry to the addresses in the LEAD_RECIPIENTS script property,
 * with subject "Personally Travel Lead #PT-1001" (numbers count up from 1001).
 * Recipient addresses live only in Script Properties, never in the website or this repo.
 * Setup: see README.md in this folder.
 */

const FIELDS = [
  ['Name', 'name'],
  ['Email', 'email'],
  ['Destinations', 'destinations'],
  ['When', 'when'],
  ["Who's going", 'who'],
  ['Budget', 'budget'],
  ['The dream', 'dream'],
];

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
    const lines = FIELDS.map(([label, key]) => `${label}: ${clean_(p[key], 2000) || '(not given)'}`);
    const body = [
      `New enquiry from the Personally Travel website.`,
      ``,
      `Lead number: ${lead}`,
      `Received: ${new Date().toString()}`,
      ``,
      ...lines,
      ``,
      `Reply to this email to answer ${name} directly.`,
    ].join('\n');

    MailApp.sendEmail({
      to: recipients,
      subject: `Personally Travel Lead #${lead}`,
      body: body,
      name: 'Personally Travel Website',
      replyTo: email,
    });

    return json_({ ok: true, lead: lead });
  } catch (err) {
    console.error(err);
    return json_({ ok: false, error: 'server' });
  }
}

function nextLeadNumber_(props) {
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const n = Number(props.getProperty('LEAD_COUNTER') || '1000') + 1;
    props.setProperty('LEAD_COUNTER', String(n));
    return `PT-${n}`;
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
  const res = doPost({ parameter: { name: 'Test', email: 'test@example.com', budget: '$5k – $10k', dream: 'Setup test' } });
  console.log(res.getContent());
}
