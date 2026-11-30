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
| `assets/site.css`, `assets/site.js` | Main-site styles and the mobile menu script |
| `assets/analytics.js` | Google Analytics, loaded by every page. The measurement ID is set here. |
| `assets/img/`, `assets/video/` | Images and the two demo videos, copied from Squarespace |
| `s/*.pdf` | PDFs that articles link to (same paths as on Squarespace) |
| `netlify.toml` | Redirects (old Squarespace URL mappings, go.advantien.com) and headers |
| `sitemap.xml`, `robots.txt` | For search engines. Add new pages to `sitemap.xml` by hand. |

The header, navigation and footer are repeated in every main-site page. To change them,
find and replace across the `.html` files.

### Adding an article
1. Copy an existing file under `news-events/`, put it at a new dated path, and edit the title, date, description and body.
2. Add it to the top of the list in `news-events.html`, and to the right category page.
3. Add its URL to `sitemap.xml`.

## Landing pages

| Path | Purpose |
|---|---|
| `/impact/` | Financial Impact page. The printed QR code encodes `advantien.com/impact`. |
| `/case-costing/` | Case costing demo request page |

Landing pages follow different rules from the main site:
- One folder per page with `index.html` inside, self-contained. They don't use the site
  header, footer or `site.css`.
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
| `contact` | /contact | first/last name, organization, email, phone, message |
| `free-report` | /free-implant-report (top and bottom; the `placement` field says which) | first/last name, email, phone |
| `impact-lead` | /impact/ | see the page |
| `case-costing-demo` | /case-costing/ | see the page |

Spam protection is a honeypot field (`bot-field`). The free tier includes 100 submissions
a month across all forms. Forms only work on the deployed site, not in a local preview.

## One-time setup and cutover

### 1. Netlify site
1. Netlify → **Add new site → Import an existing project → GitHub** → this repo. The
   Netlify GitHub App is already installed on the `advantien` org; grant it access to this repo.
2. Leave the build command empty and set the publish directory to `.`. `netlify.toml` already does this.
3. **Site configuration → Forms → enable form detection**, then redeploy.
4. **Forms → Form notifications → Add notification → Email** for each of the four forms.
   `impact-lead` and `case-costing-demo` went to jcornely@advantien.com on the old site.
5. Test on the `*.netlify.app` URL: submit each form, check the emails arrive, and click through the pages.

### 2. Google Analytics
Create a GA4 property and web data stream for `advantien.com`, then put the measurement ID
(`G-…`) in `assets/analytics.js`. It only reports on advantien.com, not on previews.

### 3. advantien.com (DNS is at GoDaddy)
1. Netlify → **Domain management → Add a domain** → `advantien.com` (it will offer `www.advantien.com` too).
   Make `advantien.com` the primary domain, because that's the canonical URL Squarespace used.
2. GoDaddy → DNS for advantien.com:
   - **A** record `@` → `75.2.60.5` (replace the four Squarespace `198.x` A records)
   - **CNAME** `www` → `<new-site>.netlify.app` (replace `ext-cust.squarespace.com`)
   - Leave **MX** and **TXT** (SPF, Google verification) alone.
3. Back in Netlify, wait for DNS to verify, then **HTTPS → Provision certificate**.
4. Check `https://advantien.com`, `https://www.advantien.com` (redirects to the bare domain),
   `https://advantien.com/impact` (the landing page) and the forms on the live domain.

### 4. go.advantien.com → this site
1. On the old landing-pages Netlify site: **Forms → each form → Download as CSV**
   to keep past submissions. They are deleted with the site.
2. Old site → **Domain management** → remove `go.advantien.com`.
3. This site → **Domain management → Add a domain alias** → `go.advantien.com`.
4. GoDaddy → change the `go` CNAME to `<new-site>.netlify.app`.
5. Check that `https://go.advantien.com/impact/` redirects to `https://advantien.com/impact/`.
6. Delete the old Netlify site, and archive the `advantien/web-pages` GitHub repo.

### 5. Squarespace
Once the live domain has served the Netlify site for a day or two without problems,
cancel the Squarespace subscription. Remove the domain connection there first so it doesn't
try to reclaim it.
