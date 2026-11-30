#!/usr/bin/env python3
"""Stamp the shared header, footer and font link into every main-site page.

The site has no build step: each page carries its own copy of the header and footer.
Edit layout/header.html or layout/footer.html, then run from the repo root:

    python3 scripts/layout.py          # rewrite pages
    python3 scripts/layout.py --check  # exit 1 if any page is out of date

The current page's nav link gets aria-current="page" and its dropdown gets class "active".
Landing pages (impact/, case-costing/) are self-contained and are skipped.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
         'family=Inter:wght@400;500;600;700;800&display=swap">')
SKIP = ('impact/', 'case-costing/', 'layout/', 'scripts/', 'node_modules/')

# Pages whose nav highlight is another page's link.
ALIASES = {'/contact-thanks': '/contact', '/free-implant-report-thanks': '/free-implant-report'}


def url_for(rel):
    if rel.startswith('news-events'):
        return '/news-events'
    url = '/' + rel[:-5]
    return '/' if url == '/index' else ALIASES.get(url, url)


def header_for(url):
    html = (ROOT / 'layout/header.html').read_text().rstrip('\n')
    link = f'<a href="{url}">'
    if url != '/' and link in html:
        html = html.replace(link, f'<a href="{url}" aria-current="page">', 1)
        # Mark the dropdown that contains the current link.
        i = html.index('aria-current="page"')
        j = html.rfind('<li class="has-sub">', 0, i)
        if j != -1 and html.rfind('</ul>\n        </li>', j, i) == -1:
            html = html[:j] + '<li class="has-sub active">' + html[j + len('<li class="has-sub">'):]
    return html


def stamp(text, url):
    footer = (ROOT / 'layout/footer.html').read_text().rstrip('\n')
    text, n1 = re.subn(r'<header class="site-header">.*?</header>', lambda m: header_for(url), text, count=1, flags=re.S)
    text, n2 = re.subn(r'<footer class="site-footer">.*?</footer>', lambda m: footer, text, count=1, flags=re.S)
    text, n3 = re.subn(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2\?[^"]*">', FONTS, text, count=1)
    if (n1, n2, n3) != (1, 1, 1):
        raise SystemExit(f'{url}: expected one header, footer and font link, found {n1}/{n2}/{n3}')
    return text


def main():
    check = '--check' in sys.argv
    stale = []
    for path in sorted(ROOT.rglob('*.html')):
        rel = path.relative_to(ROOT).as_posix()
        if rel.startswith(SKIP):
            continue
        old = path.read_text()
        new = stamp(old, url_for(rel))
        if new != old:
            stale.append(rel)
            if not check:
                path.write_text(new)
    verb = 'out of date' if check else 'updated'
    print(f'{len(stale)} page(s) {verb}' + (':\n  ' + '\n  '.join(stale) if stale else ''))
    sys.exit(1 if check and stale else 0)


if __name__ == '__main__':
    main()
