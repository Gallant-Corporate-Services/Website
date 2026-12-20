# Redirecting gallantbranding.co.ke to gallant-group.com (cPanel only)

This sends every visitor of `gallantbranding.co.ke` and `www.gallantbranding.co.ke`
to `https://www.gallant-group.com/`. It changes the **website only**.
Email on `@gallantbranding.co.ke` (including sales@) keeps working, because
mail is routed by MX records, which this does not touch.

## Steps (about 5 minutes)

1. Log in to cPanel for gallantbranding.co.ke.
2. **Back up first:** open **File Manager → public_html**, select everything,
   choose **Compress**, and download the zip. This is the old site; keep it.
3. In File Manager, click **Settings** (top right) and tick
   **Show Hidden Files (dotfiles)**.
4. If `public_html/.htaccess` already exists, rename it to `.htaccess.old`.
5. Upload `htaccess.txt` from this folder into `public_html/`, then rename it
   to `.htaccess` (with the leading dot).
6. Test in a private browser window:
   - `http://gallantbranding.co.ke` → lands on gallant-group.com
   - `https://www.gallantbranding.co.ke/contact` → lands on the Contact page
7. Send a test email to sales@gallantbranding.co.ke to confirm mail still arrives.

### Alternative without editing files

cPanel → **Domains → Redirects**: Type *Temporary (302)*, domain
*gallantbranding.co.ke*, path blank, redirect to `https://www.gallant-group.com/`,
choose **Redirect with or without www.** and tick **Wild Card Redirect**.
This works but sends every old page to the home page.

## Do not

- Do not change the domain's **MX**, **SPF**, **DKIM** or **DMARC** records in
  **Zone Editor**: that would break email.
- Do not delete `public_html/.well-known/` (it renews the SSL certificate).

## Later

If gallantbranding.co.ke stays retired for good, change `R=302` to `R=301` in
`.htaccess` so Google transfers its search ranking to gallant-group.com.
