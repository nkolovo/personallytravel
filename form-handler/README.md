# Trip form handler

The "Let's start your trip" form on `index.html` posts to a small Google Apps Script web app (`Code.gs`). The script emails each enquiry to the team with the subject **Travel Personally Lead #TP-1001**, numbering leads in order, and adds each one as a row in a Google Sheet called **Travel Personally Leads**. The recipient addresses are stored in the script's settings, so they never appear in the website's source or in this repository.

## One-time setup (about 5 minutes)

1. Signed in to the Google account the emails should be sent from, open <https://script.google.com> and click **New project**. Name it "Travel Personally form".
2. Replace everything in `Code.gs` with the contents of [`Code.gs`](Code.gs) from this folder, then save.
3. Click **Project Settings** (gear icon) → **Script Properties** → **Add script property**:
   - Property `LEAD_RECIPIENTS`, value: the addresses separated by commas, for example `first@example.com,second@example.com`.
4. Back in the editor, pick `sendTestLead` in the function menu and click **Run**. Approve the permissions Google asks for. Both inboxes should get "Travel Personally Lead #TP-1001".
   (Optional: to restart numbering, edit or delete the `LEAD_COUNTER` property. Numbers continue from its value + 1.)
5. Click **Deploy** → **New deployment** → type **Web app**. Set **Execute as: Me** and **Who has access: Anyone**. Click **Deploy** and copy the **Web app URL** (ends in `/exec`).
6. In `index.html`, set `const LEAD_ENDPOINT = '...';` to that URL, then publish the site.

## Lead sheet and source tracking

Every enquiry is also logged to the **Travel Personally Leads** sheet, one row per lead (columns are matched by their header name; a column the sheet doesn't have yet, such as **Phone** or **Nights**, is added at the right-hand end the first time it's needed), with a **Status** dropdown (New, Replied, Planning, Booked, Lost) and a **Notes** column for the team. The row is written before the email is sent, so a lead is kept even if the email fails.

The site (`js/site.js`) also sends where the visitor came from, without adding anything to the visible form:

- **Source**: a short label such as `google / organic`, `newsletter / email` or `tripadvisor.com / referral`.
- **Ad tags**: the `utm_source`, `utm_medium`, `utm_campaign`, `utm_term` and `utm_content` link parameters, and whether the visit came from an ad click (Google, Meta or Microsoft click ids).
- **Referrer**: the site the visitor came from, without its query string.
- **Landing page** and **Form page**: the first page of the visit, and the page the form was sent from.
- **First visit** columns: the same details for the first time that browser came to the site (kept for 90 days), so a client who first found us on Google and came back later by typing the address is still credited to Google.

To tag a link you share (an email, a partner's site, an Instagram bio), add parameters, for example `https://travelpersonally.com/greece/?utm_source=newsletter&utm_medium=email&utm_campaign=spring-2027`.

### Turning it on (once, after updating `Code.gs`)

1. Paste the new `Code.gs` into the Apps Script project and save.
2. Pick `setupLeadSheet` in the function menu and click **Run**. Approve the new Google Sheets permission. The log shows the sheet's link, and the sheet appears in that account's Google Drive. Its id is saved as the `LEAD_SHEET_ID` script property. To use an existing sheet instead, set `LEAD_SHEET_ID` to its id (the part of its URL between `/d/` and `/edit`); the first tab is used and should have the same column headers.
3. **Deploy → Manage deployments → Edit → New version → Deploy**, so the web app URL stays the same.

To change who gets the emails later, edit `LEAD_RECIPIENTS` in Script Properties. No website change or redeploy is needed. If you change `Code.gs`, use **Deploy → Manage deployments → Edit → New version** so the URL stays the same.

Limits: a free Google account can send email to about 100 recipients a day, which is about 50 enquiries a day with two recipients.
