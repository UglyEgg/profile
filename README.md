# Rich Majewski’s personal site

Background, public projects, and writing at [rmajewski.entropy.quest](https://rmajewski.entropy.quest/).
The résumé is a secondary contact link on the About page.

## Preview locally

Requires Python 3.11 or newer.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/build.py
.venv/bin/python scripts/check.py
.venv/bin/python -m http.server 8877 --bind 127.0.0.1 --directory site
```

Open [localhost:8877](http://127.0.0.1:8877/). Builds write only to the ignored `site/` directory.
The build itself makes no network requests.

## Content and deployment

- `docs/*.md`: page content, using Markdown and HTML where layout needs it.
- `docs/writing/`: articles. Existing article URLs are preserved.
- `templates/base.html`: shared page layout and navigation.
- `docs/assets/site.css`: responsive styling, including system light/dark preference.
- `scripts/build.py`: page metadata, routes, and static build.
- `docs/feed.xml`: the curated article feed.

When adding an article, add its route and metadata to `PAGES` in `scripts/build.py`
and its entry to the writing page and feed. The sitemap is generated from those routes.

Pull requests build and check the website without deploying. A push to `main` or a
manual workflow run on `main` deploys the checked output through GitHub Pages.
Custom-domain DNS and GitHub’s **Enforce HTTPS** option are managed separately;
a site build cannot enable HTTPS enforcement.

## Images

Project screenshots are local copies from the author’s public repositories:

- [Kairna](https://github.com/UglyEgg/kairna/blob/main/docs/screenshots/utility-contents.png): Size Map of a sample SquashFS image.
- [Plainwright](https://github.com/UglyEgg/Plainwright/blob/main/images/writing.png): illustrated Markdown document. Plainwright is free to use under a proprietary license; its public repository distributes releases and documentation.
- [Plasma VPN](https://github.com/UglyEgg/proton-vpn-kde/blob/main/docs/images/overview.png): demo backend with a simulated connection.
- [Boot Story](https://github.com/UglyEgg/boot-story/blob/main/docs/images/boot-story-overview.png): startup overview.
- [zRAM Monitor](https://github.com/UglyEgg/zram-monitor/blob/main/screenshots/zram-monitor-dark.png): memory map.

The original captures were retrieved on 14 November 2026. The Nile monitor photograph
is retained from the original site. No external fonts, image hosts, analytics,
or browser JavaScript are needed to view the site.
