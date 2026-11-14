#!/usr/bin/env python3
"""Render the personal site. No network access is needed during the build."""

from html import escape
from pathlib import Path
from shutil import copytree, rmtree
from string import Template
from xml.etree import ElementTree as ET

import markdown

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs"
OUTPUT = ROOT / "site"
ORIGIN = "https://rmajewski.entropy.quest/"
PAGES = [
    ("index.md", "", "Home", "Rich Majewski — Distributed systems & software", "Senior Distributed Systems Engineer working on HPC and AI, workload planning, and operable platforms. Creator of Plainwright, DwarFSctl, and other public software."),
    ("projects.md", "projects/", "Projects", "Projects — Rich Majewski", "Desktop applications, systems tools, and experiments by Rich Majewski, including DwarFSctl, Plainwright, Plasma VPN, Boot Story, and zRAM Monitor."),
    ("about.md", "about/", "About", "About — Rich Majewski", "Rich Majewski on HPC and AI engineering, architecture, reliability, and three decades of building and operating systems."),
    ("writing.md", "writing/", "Writing", "Writing — Rich Majewski", "Writing on software, reliability, and engineering decisions by Rich Majewski."),
    ("writing/20260328-approaching_v_1.md", "writing/20260328-approaching_v_1/", "Writing", "Approaching v1.0: What Changes — Rich Majewski", "What changes when software becomes something other people depend on: failure handling, compatibility, and the promises an interface makes."),
]


def build():
    template = Template((ROOT / "templates/base.html").read_text())
    if OUTPUT.exists():
        rmtree(OUTPUT)
    OUTPUT.mkdir()
    copytree(SOURCE / "assets", OUTPUT / "assets")
    copytree(SOURCE / "images", OUTPUT / "images")
    for source, route, section, title, description in PAGES:
        depth = len(Path(route).parts)
        root = "../" * depth if depth else "./"
        body = (SOURCE / source).read_text()
        if source.startswith("writing/"):
            body = '<p class="eyebrow"><a href="../">Writing</a> / <time datetime="2026-03-28">28 March 2026</time></p>\n' + body
        content = markdown.markdown(body, extensions=["attr_list", "fenced_code", "tables"])
        navigation = "".join(
            f'<a href="{root}{path}"' + (' aria-current="page"' if label == section else '') + f'>{label}</a>'
            for label, path in [("Home", ""), ("Projects", "projects/"), ("About", "about/"), ("Writing", "writing/")]
        )
        page = template.substitute(
            title=escape(title), description=escape(description, quote=True),
            canonical=ORIGIN + route, og_type="article" if source.startswith("writing/") else "website",
            root=root, navigation=navigation, content=content,
            page_class="article" if source.startswith("writing/") else section.lower(),
        )
        target = OUTPUT / route / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page)
    (OUTPUT / "feed.xml").write_bytes((SOURCE / "feed.xml").read_bytes())
    (OUTPUT / "CNAME").write_text("rmajewski.entropy.quest\n")
    (OUTPUT / ".nojekyll").touch()
    # A real error response remains understandable with assets resolved from the custom domain.
    (OUTPUT / "404.html").write_text(template.substitute(
        title="Page not found — Rich Majewski", description="This page could not be found.",
        canonical=ORIGIN, og_type="website", root="/", navigation="", page_class="article",
        content='<p class="eyebrow">404</p><h1>That page isn’t here.</h1><p>It may have moved. <a href="/">Head back home</a> or <a href="/projects/">browse the projects</a>.</p>',
    ))
    urls = [ORIGIN + page[1] for page in PAGES]
    namespace = "http://www.sitemaps.org/schemas/sitemap/0.9"
    ET.register_namespace("", namespace)
    sitemap = ET.Element(f"{{{namespace}}}urlset")
    for url in urls:
        ET.SubElement(ET.SubElement(sitemap, f"{{{namespace}}}url"), f"{{{namespace}}}loc").text = url
    ET.ElementTree(sitemap).write(OUTPUT / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    (OUTPUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {ORIGIN}sitemap.xml\n")
    print(f"Built {len(PAGES)} pages in {OUTPUT}")


if __name__ == "__main__":
    build()
