# Advantien website

The marketing site, **advantien.com**, and its campaign landing pages, hosted on one
Netlify site. It replaced the Squarespace site in December 2026. The landing pages came
from the old `advantien/web-pages` repo (merged in with history) and used to be served
at go.advantien.com, which now redirects here.

Plain HTML and CSS, with no build step. What's in the repo is what's served.

## Layout

| Path | What it is |
|---|---|
| `index.html`, `about.html`, `faqs.html`, … | One file per page. Netlify serves `about.html` at `/about`, the same URLs Squarespace used. |
| `news-events.html` | Articles list |
| `news-events/YYYY/M/D/slug.html` | One file per article (URLs match the old blog) |
| `news-events/category/*.html` | Category listings |
| `contact-thanks.html`, `free-implant-report-thanks.html` | Pages shown after a form is submitted |
| `impact/`, `case-costing/` | Campaign landing pages, each with a `thanks/` page (see below) |
| `assets/shared.css` | Design tokens and the site header; loaded by every page, including the landing pages |
| `assets/site.css`, `assets/site.js` | Main-site styles, and the menu script (also used by the landing pages) |
| `layout/header.html`, `layout/footer.html` | The shared header and footer, stamped into every main-site page by `scripts/layout.py` |
| `assets/analytics.js` | Google Analytics, loaded by every page. The measurement ID is set here. |
| `assets/img/`, `assets/video/` | Images and the two demo videos, copied from Squarespace |
| `s/*.pdf` | PDFs that articles link to (same paths as on Squarespace) |
| `netlify.toml` | Redirects (old Squarespace URL mappings, go.advantien.com) and headers |
| `sitemap.xml`, `robots.txt` | For search engines. Add new pages to `sitemap.xml` by hand. |

The header, navigation and footer are repeated in every main-site page, but you edit them in one
place: change `layout/header.html` or `layout/footer.html`, then run

    python3 scripts/layout.py

to rewrite every page (it also marks the current page in the nav). `python3 scripts/layout.py --check`
lists pages that are out of date. The landing pages get the same header (on `/case-costing/` its button
is "Book a demo"), but keep their own styles and footer; `impact/thanks/` is left alone.

### Style
The main site uses the same house style as the landing pages: navy `#0f3251`, teal `#12798b`,
orange `#c0682f` for calls to action, Inter. The tokens are at the top of `assets/site.css`.

### Leadership headshots (About)
Each leader has a `<div class="headshot">` with initials. To add a photo, save a square image
(at least 240×240) as `assets/img/team/<first-last>.jpg` and put
`<img src="/assets/img/team/<first-last>.jpg" alt="" width="240" height="240">` inside that div
in place of the initials.

### Adding an article
1. Copy an existing file under `news-events/`, put it at a new dated path, and edit the title, date, description and body.
2. Add it to the top of the **Latest** list in `news-events.html`, and to the right category page.
   Older press items live in the collapsed **Archive** list below it; their pages and URLs stay live.
3. Add its URL to `sitemap.xml`.

## Landing pages

| Path | Purpose |
|---|---|
| `/impact/` | Financial Impact page. The printed QR code encodes `advantien.com/impact`. |
| `/case-costing/` | Case costing demo request page |

Landing pages follow different rules from the main site:
- One folder per page with `index.html` inside. They use the site header (stamped by
  `scripts/layout.py`, styled by `assets/shared.css`) but not the site footer or `site.css`.
- Styles are scoped under a page-specific class (`.adv-impact`) so pages can't affect each other.
- House style: navy `#0f3251`, teal `#12798b`, orange `#c0682f`, Inter. See the Advantien
  project doc `claude/house-style.md`.
- Disclaimers and figures must match the current printed collateral. The source of truth
  for numbers is the Financial Impact one-pager.
- Put the analytics tag in a new page's `<head>`: `<script src="/assets/analytics.js" async></script>`.
- If you want a no-slash URL like `/impact`, add a redirect in `netlify.toml`.

## Day-to-day workflow

- **Publish a change:** push to `main`. Netlify deploys in about 30 seconds.
- **Review first:** open a pull request. Netlify posts a **Deploy Preview** URL on it to
  share for sign-off; merge to go live.
- **Preview locally:** `npx serve -l 4321 .`. `serve` maps `/about` to `about.html`, the same way Netlify does.

## Forms (Netlify Forms)

| Form name | Where | Fields |
|---|---|---|
| `contact` | /contact | name, email, phone (optional), message |
| `free-report` | /free-implant-report (top and bottom; the `placement` field says which) | name, email, phone (optional) |
| `impact-lead` | /impact/ | see the page |
| `case-costing-demo` | /case-costing/ | see the page |

Spam protection is a honeypot field (`bot-field`). The free tier includes 100 submissions
a month across all forms. Forms only work on the deployed site, not in a local preview.

## One-time setup and cutover

This repo deploys to the existing **advantien** Netlify site (`advantien.netlify.app`), the
one that used to deploy `advantien/web-pages`. Reusing it keeps the site name, the
`go.advantien.com` domain, form settings and past submissions.

### 1. Point the Netlify site at this repo
1. GitHub → `advantien` org → **Settings → GitHub Apps → Netlify → Configure** → give it
   access to `advantien/website`.
2. Netlify → advantien site → **Site configuration → Build & deploy → Continuous deployment →
   Repository → Manage repository → Link to a different repository** → `advantien/website`,
   branch `main`. Leave the build command empty; the publish directory is `.` (set in `netlify.toml`).
3. Trigger a deploy. Form detection is already on, so the new `contact` and `free-report`
   forms are picked up alongside `impact-lead` and `case-costing-demo`.
4. **Forms → Form notifications → Add notification → Email** for `contact` and `free-report`.
   The two landing-page forms keep their existing notifications.
5. Test on `https://advantien.netlify.app`: click through the pages and submit each form.

Until the DNS switch below, `go.advantien.com` serves this repo too, so `/impact/` and
`/case-costing/` keep working at their old addresses, and so does the QR code
(Squarespace still redirects `advantien.com/impact` there).

### 2. Google Analytics
Already set: the GA4 measurement ID lives in `assets/analytics.js`. It only reports on
advantien.com and go.advantien.com, not on previews.

### 3. advantien.com (DNS is at GoDaddy)
1. Netlify → **Domain management → Add a domain** → `advantien.com` (it will offer `www.advantien.com` too).
   Make `advantien.com` the primary domain, because that's the canonical URL Squarespace used.
   Keep `go.advantien.com` on the site as a domain alias.
2. GoDaddy → DNS for advantien.com:
   - **A** record `@` → `75.2.60.5` (replace the four Squarespace `198.x` A records)
   - **CNAME** `www` → `advantien.netlify.app` (replace `ext-cust.squarespace.com`)
   - Leave **MX**, **TXT** (SPF, Google verification) and the `go` CNAME alone.
3. Back in Netlify, wait for DNS to verify, then **HTTPS → Provision certificate**.
4. Check `https://advantien.com`, `https://www.advantien.com` (redirects to the bare domain),
   `https://advantien.com/impact` (the landing page) and the forms on the live domain.

### 4. Send go.advantien.com to advantien.com
Only after step 3 works: in `netlify.toml`, uncomment the `go.advantien.com` redirect and push.
Then check that `https://go.advantien.com/impact/` lands on `https://advantien.com/impact/`.
Archive the `advantien/web-pages` GitHub repo once this works.

### 5. Squarespace
Once the live domain has served the Netlify site for a day or two without problems,
cancel the Squarespace subscription. Remove the domain connection there first so it doesn't
try to reclaim it.
