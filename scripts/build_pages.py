"""Write the tutorial pages and the site navigation from data/*.json.

Generates docs/index.md, a folder per module in docs/ and the marked part of the nav in
zensical.toml. With --check, writes nothing and fails if any of them is out of date.
"""

import argparse
import json
import re
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
CONFIG = ROOT / "zensical.toml"
CHANNEL = "https://www.youtube.com/@TerraPipe"
URL = re.compile(r"https?://[^\s<>]+[^\s<>.,;:)]")
NAV = re.compile(r"(  # tutorials:start\n).*?(  # tutorials:end\n)", re.DOTALL)


def short_title(video):
    """Return a video's title without the "in RustGIS" that every page would repeat."""
    return video["title"].replace(" in RustGIS", "")


def clock(seconds):
    """Format a duration in seconds as m:ss."""
    return f"{seconds // 60}:{seconds % 60:02}"


def count(videos):
    """Describe a list of videos by number and total length in minutes."""
    return f"{len(videos)} videos · {round(sum(v['duration'] for v in videos) / 60)} min"


def markdown(text):
    """Escape plain text for Markdown and turn its URLs into links.

    Args:
        text: Plain text from a YouTube description.

    Returns:
        The equivalent Markdown.
    """
    parts, end = [], 0
    for match in URL.finditer(text):
        parts += [re.sub(r"([\\`*_\[\]<>#])", r"\\\1", text[end : match.start()])]
        parts += [f"<{match[0]}>"]
        end = match.end()
    parts.append(re.sub(r"([\\`*_\[\]<>#])", r"\\\1", text[end:]))
    return "".join(parts)


def split_description(description):
    """Split a YouTube description into the parts a tutorial page shows.

    Args:
        description: The full description.

    Returns:
        A tuple of the introduction, the list of steps, the list of data credits and the
        author paragraph, which is None if there is none.
    """
    intro, *rest = description.split("\n\n")
    steps = []
    if rest and rest[0].startswith("In this video:\n"):
        steps = rest.pop(0).split("\n")[1:]
    author = next((p for p in rest if p.startswith("Made by ")), None)
    credits = [
        p
        for p in rest
        if not p.startswith(("Use RustGIS in your browser:", "Series “", "Made by "))
    ]
    return intro, [s.removeprefix("•").strip() for s in steps], credits, author


def front_matter(description, video):
    """Build a page's front matter, with a video's thumbnail for link previews."""
    return (
        f"---\ndescription: {json.dumps(description, ensure_ascii=False)}\n"
        f"image: https://i.ytimg.com/vi/{video['id']}/maxresdefault.jpg\n---\n\n"
    )


def card(href, video, title, meta, text=""):
    """Build a thumbnail card.

    Args:
        href: The card's link, relative to the URL of the page it is on.
        video: The video whose thumbnail to show.
        title: The card's title.
        meta: The small line above the title.
        text: Optional text under the title.

    Returns:
        The card as one line of HTML.
    """
    thumb = f"https://i.ytimg.com/vi/{video['id']}"
    body = f"<span>{escape(text)}</span>" if text else ""
    return (
        f'<a class="video-card" href="{href}">'
        f'<img src="{thumb}/mqdefault.jpg" srcset="{thumb}/mqdefault.jpg 320w, '
        f'{thumb}/maxresdefault.jpg 1280w" sizes="(max-width: 480px) 90vw, 300px" '
        f'width="320" height="180" alt="" loading="lazy">'
        f"<small>{escape(meta)}</small><strong>{escape(title)}</strong>{body}</a>"
    )


def grid(cards):
    """Wrap cards in a grid."""
    return '<div class="video-grid">\n' + "\n".join(cards) + "\n</div>\n"


def home_page(modules):
    """Build the home page."""
    videos = [v for m in modules for v in m["videos"]]
    first = modules[0]["videos"][0]
    summary = "Short video tutorials for RustGIS, one task at a time."
    cards = [
        card(
            f"{m['slug']}/",
            m["videos"][0],
            m["title"],
            f"Module {m['number']} · {count(m['videos'])}",
            m["summary"],
        )
        for m in modules
    ]
    return (
        front_matter(summary, first)
        + f"""# RustGIS Tutorials

Learn [RustGIS](https://rustgis.app) one task at a time. Each of these {len(videos)} videos takes
about a minute, and its page lists the steps and credits any data it uses. New to RustGIS?
Start with module 1.

[Start with the first video]({modules[0]["slug"]}/{page_name(first)}){{ .md-button .md-button--primary }}
[Open RustGIS in your browser](https://web.rustgis.app){{ .md-button }}

## Modules

{grid(cards)}
## About the videos

The videos are published on the [TerraPipe channel]({CHANNEL}), which also has tutorials for
[GeoLibre](https://tutorials.geolibre.app) and [terrio](https://tutorials.terrio.dev). For written
documentation, see the [RustGIS user guide](https://rustgis.app/user-guide/).
"""
    )


def page_name(video):
    """Return the file name of a video's page."""
    return f"{video['slug']}.md"


def module_page(module):
    """Build a module's index page."""
    cards = [
        card(
            f"{v['slug']}/",
            v,
            short_title(v),
            f"{v['module']}.{v['lesson']} · {clock(v['duration'])}",
        )
        for v in module["videos"]
    ]
    playlist = (
        f"[Watch the playlist on YouTube](https://www.youtube.com/playlist?list={module['playlist']})"
        "{ .md-button }\n\n"
        if module["playlist"]
        else ""
    )
    return (
        front_matter(module["summary"], module["videos"][0])
        + f"# {module['number']}. {module['title']}\n\n{module['summary']}\n\n"
        + f"**{count(module['videos'])}**\n\n{playlist}{grid(cards)}"
    )


def video_page(module, video):
    """Build a tutorial's page."""
    intro, steps, credits, author = split_description(video["description"])
    published = f"{video['published'][:4]}-{video['published'][4:6]}-{video['published'][6:]}"
    page = front_matter(intro, video) + f"""# {markdown(short_title(video))}

<div class="video-embed">
  <iframe src="https://www.youtube-nocookie.com/embed/{video["id"]}" title="{escape(video["title"])}" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

[Module {module["number"]}: {module["title"]}](index.md) · Lesson {video["module"]}.{video["lesson"]} · {clock(video["duration"])} · {published} · [Watch on YouTube](https://youtu.be/{video["id"]})

{markdown(intro)}
"""
    if steps:
        page += "\n## In this video\n\n" + "".join(f"- {markdown(step)}\n" for step in steps)
    if credits:
        page += "\n## Data and credits\n\n" + "\n\n".join(
            markdown(p).replace("\n", "<br>\n") for p in credits
        )
        page += "\n"
    if author:
        page += "\n" + markdown(author).replace("\n", "<br>\n") + "\n{ .made-by }\n"
    return page


def load_modules():
    """Load the modules, each with its videos in lesson order.

    Returns:
        The modules from data/modules.json that have videos, with a "videos" list added.
    """
    modules = json.loads((ROOT / "data" / "modules.json").read_text())
    videos = json.loads((ROOT / "data" / "videos.json").read_text())
    unknown = {v["module"] for v in videos} - {m["number"] for m in modules}
    if unknown:
        sys.exit(f"Add module {sorted(unknown)} to data/modules.json")
    for module in modules:
        module["videos"] = [v for v in videos if v["module"] == module["number"]]
        slugs = [v["slug"] for v in module["videos"]]
        if len(set(slugs)) != len(slugs):
            sys.exit(f"Two videos of module {module['number']} have the same slug")
    return [m for m in modules if m["videos"]]


def build():
    """Build every generated file.

    Returns:
        A dict of file contents by path.
    """
    modules = load_modules()
    files = {DOCS / "index.md": home_page(modules)}
    nav = ""
    for module in modules:
        folder = module["slug"]
        files[DOCS / folder / "index.md"] = module_page(module)
        nav += f'  {{ "{module["number"]}. {module["title"]}" = [\n    "{folder}/index.md",\n'
        for video in module["videos"]:
            files[DOCS / folder / page_name(video)] = video_page(module, video)
            label = json.dumps(
                f"{video['module']}.{video['lesson']} {short_title(video)}", ensure_ascii=False
            )
            nav += f'    {{ {label} = "{folder}/{page_name(video)}" }},\n'
        nav += "  ] },\n"
    files[CONFIG] = NAV.sub(lambda m: m[1] + nav + m[2], CONFIG.read_text())
    return files


def main():
    """Write the generated files, or check that they are up to date."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if a file is out of date")
    args = parser.parse_args()

    files = build()
    stale = [p for p in DOCS.rglob("*.md") if p not in files]
    changed = [p for p, text in files.items() if not p.exists() or p.read_text() != text]
    if args.check:
        for path in stale + changed:
            print(f"out of date: {path.relative_to(ROOT)}")
        sys.exit("Run python scripts/build_pages.py" if stale or changed else 0)
    for path in stale:
        path.unlink()
    for path in changed:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(files[path])
    print(f"{len(files)} files: {len(changed)} written, {len(stale)} removed")


if __name__ == "__main__":
    main()
