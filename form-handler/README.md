# Trip form handler

The "Let's start your trip" form on `index.html` posts to a small Google Apps Script web app (`Code.gs`). The script emails each enquiry to the team with the subject **Personally Travel Lead #PT-1001**, numbering leads in order. The recipient addresses are stored in the script's settings, so they never appear in the website's source or in this repository.

## One-time setup (about 5 minutes)

1. Signed in to the Google account the emails should be sent from, open <https://script.google.com> and click **New project**. Name it "Personally Travel form".
2. Replace everything in `Code.gs` with the contents of [`Code.gs`](Code.gs) from this folder, then save.
3. Click **Project Settings** (gear icon) → **Script Properties** → **Add script property**:
   - Property `LEAD_RECIPIENTS`, value: the addresses separated by commas, for example `first@example.com,second@example.com`.
4. Back in the editor, pick `sendTestLead` in the function menu and click **Run**. Approve the permissions Google asks for. Both inboxes should get "Personally Travel Lead #PT-1001".
   (Optional: to restart numbering, edit or delete the `LEAD_COUNTER` property. Numbers continue from its value + 1.)
5. Click **Deploy** → **New deployment** → type **Web app**. Set **Execute as: Me** and **Who has access: Anyone**. Click **Deploy** and copy the **Web app URL** (ends in `/exec`).
6. In `index.html`, set `const LEAD_ENDPOINT = '...';` to that URL, then publish the site.

To change who gets the emails later, edit `LEAD_RECIPIENTS` in Script Properties. No website change or redeploy is needed. If you change `Code.gs`, use **Deploy → Manage deployments → Edit → New version** so the URL stays the same.

Limits: a free Google account can send email to about 100 recipients a day, which is about 50 enquiries a day with two recipients.
