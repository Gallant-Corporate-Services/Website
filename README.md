# Gallant Corporate Services website

[![Check](https://github.com/Gallant-Corporate-Services/Website/actions/workflows/check.yml/badge.svg)](https://github.com/Gallant-Corporate-Services/Website/actions/workflows/check.yml)

Static website for Gallant Corporate Services Ltd, served at https://gallant-group.com/.
Plain HTML, one stylesheet and one small script: no framework, no build step at deploy time,
and no third-party scripts or fonts.

## Structure

| Path | What it is |
| --- | --- |
| `index.html` | Home |
| `group/`, `services/`, `divisions/`, `contact/`, `brand/` | Main pages (each folder has an `index.html`, so URLs are clean) |
| `privacy/`, `terms/`, `cookies/` | Legal pages |
| `404.html` | Not-found page (GitHub Pages serves it automatically) |
| `assets/css/site.css` | All styles |
| `assets/js/site.js` | Menu, scroll reveals, enquiry form, swatch copy |
| `assets/fonts/` | Inter variable font, self-hosted (SIL Open Font License) |
| `tools/build.py` | Generates every page from one shared header, footer and head |
| `deploy/gallantbranding.co.ke/` | How to redirect the old domain from cPanel |
| `sitemap.xml`, `robots.txt`, `llms.txt` | Search engines and AI answer engines |

## Editing

Page copy, services, offices, clients and FAQs all live in `tools/build.py`. Edit there, then run:

```bash
python3 tools/build.py
```

and commit the regenerated HTML. Do not hand-edit the generated `index.html` files:
the next build overwrites them.

## Enquiry form

The contact form posts to `/api/enquiry` (`api/enquiry.js`, a Vercel function), which emails the
enquiry through Gallant's own mail server. It needs these settings in Vercel, under Project,
Settings, Environment Variables. Never commit them:

- `SMTP_HOST`: the outgoing mail server
- `SMTP_USER`: the mailbox that sends, for example sales@gallantbranding.co.ke
- `SMTP_PASS`: that mailbox's password
- `SMTP_PORT` (optional, 465) and `MAIL_TO` (optional, the inbox that receives; same as `SMTP_USER`)

Redeploy after changing them. If sending fails, the form says so and offers email and phone instead.

## Local preview

```bash
python3 -m http.server 8080
```

then open http://localhost:8080/ (opening files directly with `file://` breaks the root-absolute paths).

## Security

To report a security issue, see [SECURITY.md](SECURITY.md). Please do not open a public issue.

## License

© Gallant Corporate Services Ltd. All rights reserved. The site's content, logos and brand assets
may not be reused without permission. The Inter and Instrument Serif fonts are used under the SIL Open Font License
(`assets/fonts/OFL.txt`).
