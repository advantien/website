# Advantien website

The main marketing site, **advantien.com**, hosted on Netlify. It replaced the Squarespace
site in December 2026. Campaign and landing pages live separately in
[`advantien/web-pages`](https://github.com/advantien/web-pages) at go.advantien.com.

Plain HTML and CSS, with no build step. What's in the repo is what's served.

## Layout

| Path | What it is |
|---|---|
| `index.html`, `about.html`, `faqs.html`, … | One file per page. Netlify serves `about.html` at `/about`, the same URLs Squarespace used. |
| `news-events.html` | Articles list |
| `news-events/YYYY/M/D/slug.html` | One file per article (URLs match the old blog) |
| `news-events/category/*.html` | Category listings |
| `contact-thanks.html`, `free-implant-report-thanks.html` | Pages shown after a form is submitted |
| `assets/site.css`, `assets/site.js` | Shared styles and the mobile menu script |
| `assets/img/`, `assets/video/` | Images and the two demo videos, copied from Squarespace |
| `s/*.pdf` | PDFs that articles link to (same paths as on Squarespace) |
| `netlify.toml` | Redirects (including `/impact` for the printed QR code) and headers |
| `sitemap.xml`, `robots.txt` | For search engines. Add new pages to `sitemap.xml` by hand. |

The header, navigation and footer are repeated in every page. To change them, find
and replace across all `.html` files.

### Adding an article
1. Copy an existing file under `news-events/`, put it at a new dated path, and edit the title, date, description and body.
2. Add it to the top of the list in `news-events.html`, and to the right category page.
3. Add its URL to `sitemap.xml`.

## Preview locally

```bash
npx serve -l 4321 .
```

`serve` maps `/about` to `about.html`, the same way Netlify does.

## Forms (Netlify Forms)

| Form name | Where | Fields |
|---|---|---|
| `contact` | /contact | first/last name, organization, email, phone, message |
| `free-report` | /free-implant-report (top and bottom; the `placement` field says which) | first/last name, email, phone |

Spam protection is a honeypot field (`bot-field`). Free tier includes 100 submissions a month.

## One-time setup and cutover

### 1. Netlify site
1. Netlify → **Add new site → Import an existing project → GitHub**. Pick this repo
   (the Netlify GitHub App is already installed on the `advantien` org for `web-pages`;
   grant it access to this repo too).
2. Leave the build command empty and set the publish directory to `.`. `netlify.toml` already does this.
3. **Site configuration → Forms → enable form detection**, then redeploy. New sites have it
   off, and forms won't be picked up without it.
4. **Forms → Form notifications → Add notification → Email** for each form (`contact`, `free-report`).
5. Test on the `*.netlify.app` URL: submit both forms, check the emails arrive, and click through every page.

### 2. Domain (DNS is at GoDaddy)
1. Netlify → **Domain management → Add a domain** → `advantien.com` (it will offer `www.advantien.com` too).
   Make `advantien.com` the primary domain, because that's the canonical URL Squarespace used.
2. GoDaddy → DNS for advantien.com:
   - **A** record `@` → `75.2.60.5` (replace the four Squarespace `198.x` A records)
   - **CNAME** `www` → `<your-site>.netlify.app` (replace `ext-cust.squarespace.com`)
   - Leave **MX**, **TXT** (SPF, Google verification) and the `go` CNAME alone.
3. Back in Netlify, wait for DNS to verify, then **HTTPS → Provision certificate**.
4. Check: `https://advantien.com`, `https://www.advantien.com` (redirects to the bare domain),
   `https://advantien.com/impact` (goes to the landing page), and both forms on the live domain.

### 3. Squarespace
Once the live domain has served the Netlify site for a day or two without problems,
cancel the Squarespace subscription. Remove the domain connection there first so it doesn't
try to reclaim it.
