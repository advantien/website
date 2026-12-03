#!/usr/bin/env python3
"""Stamp the shared header, footer and stylesheet links into the site's pages.

The site has no build step: each page carries its own copy of the header and footer.
Edit layout/header.html or layout/footer.html, then run from the repo root:

    python3 scripts/layout.py          # rewrite pages
    python3 scripts/layout.py --check  # exit 1 if any page is out of date

The current page's nav link gets aria-current="page" and its dropdown gets class "active".
Landing pages (LANDING below) get the header only: they keep their own styles and footer,
and load assets/shared.css instead of assets/site.css. Other pages under impact/ and
case-costing/ (e.g. impact/thanks/) are left alone.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
         'family=Inter:ital,wght@0,400;0,500;0,600;0,700;0,800;1,400;1,500;1,600;1,700;1,800&display=swap">')
SHARED_CSS = '<link rel="stylesheet" href="/assets/shared.css">'
SKIP = ('impact/', 'case-costing/', 'layout/', 'scripts/', 'node_modules/')

# Landing pages that get the site header: path -> URL whose nav link is highlighted.
LANDING = {
    'impact/index.html': '/impact/',
    'case-costing/index.html': '/case-costing/',
    'case-costing/thanks/index.html': '/case-costing/',
}
# Pages whose orange header button differs from the default (free implant report).
CTA = {'case-costing/index.html': ('#demo', 'Book a demo')}

# Pages whose nav highlight is another page's link.
ALIASES = {'/contact-thanks': '/contact', '/free-implant-report-thanks': '/free-implant-report'}


def url_for(rel):
    if rel in LANDING:
        return LANDING[rel]
    if rel.startswith('news-events'):
        return '/news-events'
    url = '/' + rel[:-5]
    return '/' if url == '/index' else ALIASES.get(url, url)


def header_for(rel):
    url = url_for(rel)
    html = (ROOT / 'layout/header.html').read_text().rstrip('\n')
    link = f'<a href="{url}">'
    if url != '/' and link in html:
        html = html.replace(link, f'<a href="{url}" aria-current="page">', 1)
        # Mark the dropdown that contains the current link.
        i = html.index('aria-current="page"')
        j = html.rfind('<li class="has-sub">', 0, i)
        if j != -1 and html.rfind('</ul>\n        </li>', j, i) == -1:
            html = html[:j] + '<li class="has-sub active">' + html[j + len('<li class="has-sub">'):]
    if rel in CTA:
        href, label = CTA[rel]
        html, n = re.subn(r'<li class="cta"><a href="[^"]*">[^<]*</a></li>',
                          f'<li class="cta"><a href="{href}">{label}</a></li>', html)
        assert n == 1, 'layout/header.html: expected one <li class="cta">'
    return html


def stamp(text, rel):
    text, n1 = re.subn(r'<header class="site-header">.*?</header>', lambda m: header_for(rel), text, count=1, flags=re.S)
    if rel in LANDING:
        if n1 != 1 or SHARED_CSS not in text:
            raise SystemExit(f'{rel}: expected one site header and a link to /assets/shared.css')
        return text
    footer = (ROOT / 'layout/footer.html').read_text().rstrip('\n')
    text, n2 = re.subn(r'<footer class="site-footer">.*?</footer>', lambda m: footer, text, count=1, flags=re.S)
    text, n3 = re.subn(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2\?[^"]*">', FONTS, text, count=1)
    if (n1, n2, n3) != (1, 1, 1):
        raise SystemExit(f'{rel}: expected one header, footer and font link, found {n1}/{n2}/{n3}')
    if SHARED_CSS not in text:
        text = text.replace('<link rel="stylesheet" href="/assets/site.css">',
                            SHARED_CSS + '\n<link rel="stylesheet" href="/assets/site.css">', 1)
    return text


def main():
    check = '--check' in sys.argv
    stale = []
    for path in sorted(ROOT.rglob('*.html')):
        rel = path.relative_to(ROOT).as_posix()
        if rel.startswith(SKIP) and rel not in LANDING:
            continue
        old = path.read_text()
        new = stamp(old, rel)
        if new != old:
            stale.append(rel)
            if not check:
                path.write_text(new)
    verb = 'out of date' if check else 'updated'
    print(f'{len(stale)} page(s) {verb}' + (':\n  ' + '\n  '.join(stale) if stale else ''))
    sys.exit(1 if check and stale else 0)


if __name__ == '__main__':
    main()
