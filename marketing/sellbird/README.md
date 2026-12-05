# Sellbird for Timbro

Config for [Sellbird](https://github.com/ethanplusai/sellbird), the open-source
outreach tool, set up to find cafés, bars, pastry shops, gelato shops and salons
in Milan and write to their owners about Timbro.

## Files
- `sellbird.local.yaml`: copy to the root of your Sellbird folder. It replaces
  `sellbird.yaml` completely.
- `email_rules.md`: copy to `skills/email_rules.md` in the Sellbird folder.
  Emails are in Italian, the first one only asks permission to send their
  ready-made card (no price, no link), then one follow-up.

## Before the first run (lines marked TODO)
1. `compliance.postal_address`: once the business has a registered address.
2. `compliance.do_not_contact`: domains of cafés already on Timbro.
3. `warmup.start_date` if the mailbox is new.

## Settings worth knowing
- Sends from your personal Gmail (free). Never through Resend: it bans cold email.
- Every email waits for your approval (`require_approval: true`), max 20 a day,
  weekdays 10:00 to 17:00 in the café's time zone.
- Precleared (the automatic cold-email legal check) is off: it only supports
  senders in 14 countries, and Poland is not one. Italian law usually needs
  consent for marketing email, even to businesses, which is why the first email
  only asks permission. Not legal advice.
- Sellbird's built-in opt-out phrase matching doesn't cover Italian; the model
  still reads every reply for a request to stop.
- To add cities, add them under `icp.geography` with `"lat,lon"` in
  `icp.geo_coordinates`.

## Install on your computer
```
git clone https://github.com/ethanplusai/sellbird.git
cd sellbird
pip install -e .
```
Then copy the two files, add the mailbox in `.env`, and run `sellbird dashboard`.
