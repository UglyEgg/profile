#!/usr/bin/env python3
"""Check generated HTML, including links and anchors across pages."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1] / 'site'


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path = path
        self.ids = set()
        self.links = []
        self.h1s = 0
        self.errors = []
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'h1':
            self.h1s += 1
        if 'id' in attrs:
            if attrs['id'] in self.ids:
                self.errors.append(f"duplicate id: {attrs['id']}")
            self.ids.add(attrs['id'])
        if tag in ('a', 'link') and attrs.get('href'):
            self.links.append(attrs['href'])
        if tag == 'img':
            self.links.append(attrs['src'])
            if not attrs.get('alt'):
                self.errors.append('image without an alternative description')


pages = {p.resolve(): Page(p) for p in ROOT.rglob('*.html')}
errors = []
link_count = 0
for path, page in pages.items():
    errors.extend(f'{path.relative_to(ROOT)}: {e}' for e in page.errors)
    if page.h1s != 1:
        errors.append(f'{path.relative_to(ROOT)}: expected one h1, found {page.h1s}')
    for link in page.links:
        url = urlsplit(link)
        if url.scheme or url.netloc:
            continue
        link_count += 1
        target = ((ROOT if url.path.startswith('/') else path.parent) / unquote(url.path).lstrip('/')).resolve() if url.path else path
        if target.is_dir():
            target /= 'index.html'
        if not target.is_relative_to(ROOT) or not target.is_file():
            errors.append(f'{path.relative_to(ROOT)}: missing target {link}')
        elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
            errors.append(f'{path.relative_to(ROOT)}: missing anchor {link}')
if errors:
    raise SystemExit('\n'.join(errors))
print(f'Checked {len(pages)} HTML pages and {link_count} local links; no broken targets, duplicate IDs, missing image descriptions, or heading errors.')
