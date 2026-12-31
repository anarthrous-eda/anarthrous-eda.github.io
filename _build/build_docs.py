"""Render Markdown guides into the public product directories, beside their overview pages."""

from __future__ import annotations

import json
import re
import tomllib
from html import escape, unescape
from pathlib import Path
from typing import Any

from markdown_it import MarkdownIt

import build
import pdn_plot
import transient_player
import verification

ROOT = Path(__file__).resolve().parent.parent
# A product shows the sections its catalogue has entries for.
SECTIONS = {"tutorials": "Tutorials", "guide": "User guide", "verification": "Verification"}
MD = MarkdownIt("commonmark", {"html": False}).enable("table")
SEARCH_ICON = """<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10" cy="10" r="7"/>
<path d="m15 15 6 6"/></svg>"""
DOWNLOAD = """<svg aria-hidden="true" viewBox="0 0 24 24">
<path d="M12 3v12m-5-5 5 5 5-5M4 16v5h16v-5"/></svg>"""


def plain(html: str) -> str:
    html = re.sub("<svg.*?</svg>", " ", html, flags=re.DOTALL)
    return " ".join(unescape(re.sub("<[^>]+>", " ", html)).split())


def figure(asset: str, name: str, caption: str, options: str) -> str:
    """Use the Markdown image title for a second map or percentage highlight rectangles."""
    alt = escape(caption)
    if name.startswith("fig:"):
        drawing = verification.draw(name.removeprefix("fig:"), caption)
        return f'<figure class="chart">{drawing}<figcaption>{alt}</figcaption></figure>'
    src = asset + escape(name)
    if options.startswith("compare|"):
        _, image, left, labels = options.split("|", 3)
        right, _, start = labels.partition("|")
        position = int(start) if start else 50
        if not 0 < position < 100:
            raise ValueError(f"Divider outside {name}")
        visual = build.compare_html(
            {"compare": {"before": src, "after": asset + escape(image), "pos": position}},
            escape(left),
            escape(right),
            escape(left),
            escape(right),
            label=escape(f"Compare {left} and {right}"),
        )
        visual = f'<div class="comparison">{visual}</div>'
    else:
        outlines = []
        if options:
            for box in options.split(","):
                x, y, w, h = map(float, box.split())
                if min(x, y) < 0 or min(w, h) <= 0 or x + w > 100 or y + h > 100:
                    raise ValueError(f"Highlight outside {name}")
                outlines.append(f'<i style="left:{x}%;top:{y}%;width:{w}%;height:{h}%"></i>')
        visual = (
            f'<a class="zoom" href="{src}" aria-label="Enlarge image. {alt}">'
            f'<img loading="lazy" src="{src}" alt="{alt}">{"".join(outlines)}</a>'
        )
    return f"<figure>{visual}<figcaption>{alt}</figcaption></figure>"


def render_article(
    path: Path, asset: str, figures: dict | None = None
) -> tuple[str, list[tuple[str, str]]]:
    source = path.read_text(encoding="utf-8")
    if figures:
        source = verification.substitute(source, figures)
    tokens = MD.parse(source)
    headings = []
    for i, token in enumerate(tokens):
        for child in token.children or []:
            if child.type == "link_open" and str(child.attrs.get("href", "")).endswith(".csv"):
                child.attrSet("download", "")
        if figures and token.type == "fence" and token.info.strip() == "case":
            token.type = "html_block"
            token.content = verification.case(token.content, MD.renderInline, figures)
        if token.type == "fence" and token.info.strip() == "via-board":
            token.type = "html_block"
            token.content = transient_player.player(asset, embedded=True)
        if token.type == "heading_open" and token.tag == "h2":
            heading = tokens[i + 1].content
            anchor = re.sub("[^a-z0-9]+", "-", heading.lower()).strip("-")
            token.attrSet("id", anchor)
            headings.append((anchor, heading))
        # Only a standalone image becomes a figure. Inline Markdown remains untouched.
        if (
            token.type == "inline"
            and token.children
            and len(token.children) == 1
            and token.children[0].type == "image"
            and tokens[i - 1].type == "paragraph_open"
        ):
            image = token.children[0]
            tokens[i - 1].hidden = tokens[i + 1].hidden = True
            token.type = "html_block"
            token.content = figure(
                asset, str(image.attrs["src"]), image.content, str(image.attrs.get("title", ""))
            )
    html = MD.renderer.render(tokens, MD.options, {})
    return html.replace("<table>", '<div class="table-scroll"><table>').replace(
        "</table>", "</table></div>"
    ), headings


def download(page: dict, media: str) -> str:
    return (
        f'<a class="download" href="{media}examples/{page["download"]}" download>'
        f"{DOWNLOAD} Download {escape(page['board'])} <small>ZIP</small></a>"
    )


def meta(page: dict) -> str:
    mode = f"<span>{escape(page['mode'])}</span>" if page.get("mode") else ""
    return (
        f'<span class="meta"><span class="level {page["level"].lower()}">'
        f"{page['level']}</span>{mode}<span>~{page['minutes']} min</span></span>"
    )


def cards(items: list[dict], root: str, media: str) -> str:
    result = []
    for page in items:
        url = root + page["path"]
        result.append(f"""<div class="card" data-level="{page["level"]}">
<a href="{url}"><div class="thumb"><img src="{media}{page["image"]}" alt=""></div>
<div class="details">{meta(page)}<h3>{escape(page["title"])} {build.ARROW}</h3>
<p>{escape(page["summary"])}</p></div></a>
{download(page, media)}</div>""")
    return '<div class="cards">' + "".join(result) + "</div>"


def guide_list(items: list[dict], root: str, media: str, *, compact: bool = False) -> str:
    """A chapter starts at its first article. List the same topics in both directories."""
    chapters: list[list[dict]] = []
    for page in items:
        if page.get("chapter") or not chapters:
            chapters.append([])
        chapters[-1].append(page)
    blocks = []
    heading = "h3" if compact else "h2"
    for number, pages in enumerate(chapters, 1):
        first = pages[0]
        title = ""
        if first.get("chapter"):
            image = ""
            if first.get("image"):
                image = f'<img src="{media}{escape(first["image"])}" alt="">'
            title = (
                f'<div class="chapter">{image}<div><span>Chapter {number:02}</span>'
                f"<{heading}>{escape(first['chapter'])}</{heading}></div></div>"
            )
        rows = []
        for page in pages:
            detail = "" if compact else f"<span>{escape(page['summary'])}</span>"
            rows.append(
                f'<a class="row" href="{root}{page["path"]}"><span>'
                f"<b>{escape(page['title'])}</b>{detail}</span>{build.ARROW}</a>"
            )
        blocks.append(f'<section>{title}<div class="rows">{"".join(rows)}</div></section>')
    style = "chapters compact" if compact else "chapters"
    return f'<div class="{style}">{"".join(blocks)}</div>'


def overview(data: dict, media: str) -> str:
    if not data.get("tutorials"):
        # A product can publish its verification before its tutorials and guide.
        return f"""<section class="band collection"><div class="eyebrow">{escape(data["topic"])}</div>
<h1>Documentation</h1>{guide_list(data["verification"], "", media)}</section>"""
    lessons = data["tutorials"]
    lead = lessons[0]
    # Keep each difficulty visible as the introductory collection grows.
    first: dict[str, dict] = {}
    checks = ""
    if data.get("verification"):
        checks = f"""
<section class="band"><div class="heading"><h2>Verification</h2>
<a href="verification/">Results summary {build.ARROW}</a></div>
{guide_list(data["verification"], "", media, compact=True)}</section>"""
    for lesson in lessons:
        first.setdefault(lesson["level"], lesson)
    featured = list(first.values())[:3]
    own = next((g for g in data["guide"] if g.get("own_board")), data["guide"][0])
    return f"""<div class="intro">
<div class="intro-copy"><div class="eyebrow">{escape(data["topic"])}</div>
<h1>{escape(lead["title"])}</h1>
<p>{escape(lead["summary"])}</p>
<div class="actions"><a class="primary" href="{lead["path"]}">Start tutorial {build.ARROW}</a>
<a href="{own["path"]}">Use your own board</a></div></div>
<figure class="relief"><img src="{media}{data["hero"]}" alt="{escape(data["hero_alt"])}">
<figcaption>{escape(data["caption"])}</figcaption></figure></div>
<section class="band"><div class="heading"><h2>Tutorials</h2>
<a href="tutorials/">Browse all {len(lessons)} {build.ARROW}</a></div>
{cards(featured, "", media)}</section>
<section class="band"><div class="heading"><h2>User guide</h2>
<a href="guide/">View all {len(data["guide"])} topics {build.ARROW}</a></div>
{guide_list(data["guide"], "", media, compact=True)}</section>{checks}"""


def collection(data: dict, group: str, root: str, media: str) -> str:
    items = data[group]
    crumb = f'<a class="back" href="{root}">← Documentation</a>'
    if group == "guide":
        body = guide_list(items, root, media)
    else:
        levels = dict.fromkeys(["All"] + [p["level"] for p in items])
        buttons = "".join(
            f'<button type="button" aria-pressed="{str(k == "All").lower()}">{escape(k)}</button>'
            for k in levels
        )
        body = f'<div class="filters" role="group" aria-label="Difficulty">{buttons}</div>' + cards(
            items, root, media
        )
    return f"""<section class="band collection">{crumb}<h1>{SECTIONS[group]}</h1>{body}</section>"""


def topic(data: dict, page: dict, root: str, media: str) -> str:
    group = page["group"]
    side = []
    if group == "tutorials":
        side.append(f'<a class="category" href="{root}tutorials/">Tutorials</a>')
    level = None
    for item in data[group]:
        if item.get("chapter"):
            side.append(f'<span class="category">{escape(item["chapter"])}</span>')
        if item.get("level") != level:
            level = item["level"]
            side.append(f'<span class="level {level.lower()}">{escape(level)}</span>')
        current = ' aria-current="page"' if item is page else ""
        side.append(f'<a{current} href="{root}{item["path"]}">{escape(item["title"])}</a>')
    toc = "".join(
        f'<a href="#{anchor}">{escape(heading)}</a>' for anchor, heading in page["headings"]
    )
    info = ""
    if group == "tutorials":
        info = f'<div class="lesson">{meta(page)}{download(page, media)}</div>'
        if page.get("transient_player"):
            info += transient_player.video_player(media)
        elif page.get("pdn_plot"):
            info += pdn_plot.figure(media, page)
        elif page.get("plot"):
            description = data.get("plot_description", page["plot_title"])
            alt = page.get("plot_alt", f"{description} for {page['board']}")
            info += f"""<figure class="result">
<a href="{media}{page["plot"]}" class="zoom">
<img src="{media}{page["plot"]}" alt="{escape(alt)}"></a>
<figcaption><b>{escape(page["plot_title"])}</b>{escape(page["plot_note"])}</figcaption></figure>"""
    elif page.get("example"):
        example = next(t for t in data["tutorials"] if t["slug"] == page["example"])
        info = (
            f'<div class="lesson"><a class="worked" href="{root}{example["path"]}">'
            f"<span>Tutorial</span> {escape(example['title'])}</a>{download(example, media)}</div>"
        )
    # Say which mode a guide page covers, for a product with more than one.
    mode = ""
    if group == "guide" and page.get("mode"):
        mode = f'<div class="eyebrow">{escape(page["mode"])}</div>'
    items = data[group]
    pos = items.index(page)
    more = items[pos + 1] if pos + 1 < len(items) else None
    if more:
        next_label, href = escape(more["title"]), root + more["path"]
    elif group == "tutorials":
        next_label, href = "All tutorials", root + "tutorials/"
    elif group == "verification":
        next_label, href = "Verification summary", root + "verification/"
    else:
        next_label, href = "All guide topics", root + "guide/"
    back = f'<a class="back" href="{root}{group}/">← {SECTIONS[group]}</a>'
    if page["path"] == group + "/":
        back = f'<a class="back" href="{root}">← Documentation</a>'
    return f"""<div class="reader">
<nav class="side" aria-label="{SECTIONS[group]}">{"".join(side)}</nav>
<article class="{group}">{back}
{mode}<h1>{escape(page["title"])}</h1><p class="summary">{escape(page["summary"])}</p>{info}
<details class="mobile-toc"><summary>On this page</summary>{toc}</details>
<div class="prose">{page["body"]}</div>
<a class="next" href="{href}">{next_label} {build.ARROW}</a></article>
<nav class="toc" aria-label="On this page"><b>On this page</b>{toc}</nav>
</div>"""


def render_page(key, data, path, *, page=None):
    tool: dict[str, Any] = build.TOOLS[key]
    root = "../" * path.count("/")
    suite = root + "../../"
    static = suite + "assets/docs/"
    media = static + key + "/"
    group = path.partition("/")[0]
    title = page["title"] if page else SECTIONS.get(group, "Documentation")
    description = page["summary"] if page else f"{tool['name']} {title} • {data['topic']}"
    if page:
        body = topic(data, page, root, media)
    elif group:
        body = collection(data, group, root, media)
    else:
        body = overview(data, media)

    nav = []
    for section, label in {"": "Overview", **SECTIONS}.items():
        if section and not data.get(section):
            continue
        current = ' aria-current="page"' if group == section else ""
        url = root + (section + "/" if section else "./")
        nav.append(f'<a href="{url}"{current}>{label}</a>')
    prompt = "Search guides and tutorials" if data.get("tutorials") else "Search documentation"
    product = root + "../"
    heading = escape(title) + " · " if path else ""
    label = (page or {}).get("edition", data.get("edition"))
    edition = "· " + escape(label) if label else f'v{escape(data["version"])}'
    extras = ""
    if page and page.get("transient_player"):
        extras = transient_player.styles(media)
    elif page and page.get("pdn_plot"):
        extras = (f'<link rel="stylesheet" href="{media}pdn.css">'
                  f'<script defer src="{media}pdn.js"></script>')
    return f"""<!doctype html>
<html lang="en-GB" style="{build.style_vars(tool)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{heading}{tool["name"]} documentation</title>
<meta name="description" content="{escape(description)}">
<link rel="icon" href="{product}{tool["icon"]}" type="image/svg+xml">
{build.THEME_HEAD}
<style>{build.COMPARE_CSS}{build.B2_CSS}</style>
<link rel="stylesheet" href="{static}docs.css">{extras}
</head>
<body data-root="{root or "./"}">
<a class="skip" href="#main">Skip to content</a>
<header><div class="bar"></div><div class="wrap mast">
<div class="identity">
<a href="{suite}" aria-label="Copperhead PCB Analysis Suite home"><img class="gem" src="{suite}assets/copperhead-gem.svg" alt=""></a>
<a href="{product}" aria-label="{tool["name"]} overview">
<img class="on-light" src="{product}{tool["word"]}" alt="{tool["name"]}">
<img class="on-dark" src="{product}{tool["word_dark"]}" alt="{tool["name"]}"></a></div>
<a href="{root or "./"}" class="brand">Documentation</a>
<nav aria-label="Main">{"".join(nav)}</nav>
<button id="open-search" aria-label="Search documentation">{SEARCH_ICON}<span>Search</span>
<kbd>Ctrl K</kbd></button>{build.TOGGLE}</div></header>
<main id="main" class="wrap">{body}</main>
<footer class="wrap"><a href="{suite}">Copperhead PCB Analysis Suite</a>
<span>{tool["name"]} {edition}</span>
<a href="{tool["cta"][1]}">{tool["cta"][0]} ↗</a></footer>
<dialog aria-label="Search documentation">
<div class="search-line">{SEARCH_ICON}
<input type="search" id="query" aria-label="Search guides" placeholder="{prompt}" autofocus>
<button id="close-search" aria-label="Close search">Esc</button></div>
<div id="results"></div></dialog>
{build.THEME_JS}{build.LOCAL_LINKS_JS}
<script>{build.SHARED_JS}</script>
<script src="{media}search.js"></script>
<script src="{static}docs.js"></script>
</body></html>
"""


def write(file: Path, content: str) -> None:
    file.parent.mkdir(exist_ok=True, parents=True)
    file.write_text(content, encoding="utf-8", newline="\n")


def generate(source: Path) -> None:
    key = source.name
    dest = ROOT / key / "docs"
    data = tomllib.loads((source / "catalogue.toml").read_text(encoding="utf-8"))
    pages = []
    search = []
    figures = verification.load_figures(source / "verification") if "verification" in data else None
    for group in SECTIONS:
        for entry in data.get(group, []):
            slug = entry["slug"]
            if not re.fullmatch(r"[a-z0-9-]+", slug):
                raise ValueError(f"Invalid page slug {slug}")
            # A section's index article takes the place of its directory page.
            path = f"{group}/" if slug == "index" else f"{group}/{slug}/"
            html, headings = render_article(
                source / group / f"{slug}.md",
                "../" * (2 + path.count("/")) + f"assets/docs/{key}/",
                figures if group == "verification" else None,
            )
            pages.append(entry)
            label = entry["title"] + (f" ({entry['mode']})" if entry.get("mode") else "")
            entry.update(path=path, group=group, body=html, headings=headings)
            # Index each section so a match can open the relevant paragraph directly.
            parts = re.split(r'<h2 id="[^"]+">.*?</h2>', html)
            if len(parts) != len(headings) + 1:
                raise ValueError(f"Unrecognised heading in {path}")
            search.append([path, label, "", entry["summary"] + " " + plain(parts[0])])
            for (anchor, heading), content in zip(headings, parts[1:], strict=True):
                search.append([path + "#" + anchor, label, heading, plain(content)])

    static = ROOT / "assets" / "docs" / key
    write(
        static / "search.js", "const guideIndex = " + json.dumps(search, ensure_ascii=False) + ";\n"
    )
    for page in data.get("tutorials", []):
        if page.get("pdn_plot"):
            write(static / page["image"], pdn_plot.preview(page["pdn_plot"]))
    directories = ["", *(f"{g}/" for g in ("guide", "tutorials") if data.get(g))]
    for path in directories:
        write(dest / path / "index.html", render_page(key, data, path))
    for page in pages:
        write(dest / page["path"] / "index.html", render_page(key, data, page["path"], page=page))
    print(f"{key} — {len(pages) + len(directories)} pages, {len(search)} search entries")


if __name__ == "__main__":
    build.build_site()
    for catalogue in sorted((ROOT / "_docs").glob("*/catalogue.toml")):
        generate(catalogue.parent)
