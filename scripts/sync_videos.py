"""Refresh data/*.json from the RustGIS tutorials on the TerraPipe channel.

Needs yt-dlp on PATH, or uv to run it with. Only videos missing from the data file, or
whose title or lesson number changed on the channel, are fetched; pass --all to fetch every
video again, which also refreshes the descriptions. A video that replaces another with the
same lesson number takes over the old page's slug, so its URL stays. A module that
data/modules.json lacks is added with a plain summary, and missing playlists are filled in.
With --all, the exit status is 3 when some video could not be read: the data is written, but
the refresh should run again.
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import urlopen

CHANNEL = "https://www.youtube.com/@TerraPipe"
FEED = "https://www.youtube.com/feeds/videos.xml"
CHANNEL_ID = "UCY-aiSOPOeNjabmjRynTWPw"
FEED_NAMES = {
    "atom": "http://www.w3.org/2005/Atom",
    "media": "http://search.yahoo.com/mrss/",
    "yt": "http://www.youtube.com/xml/schemas/2015",
}
DATA = Path(__file__).resolve().parent.parent / "data" / "videos.json"
MODULES = DATA.with_name("modules.json")
NUMBERED_TITLE = re.compile(r"^(?P<title>.*RustGIS.*?)\s*\((?P<module>\d+)\.(?P<lesson>\d+)\)$")
PLAYLIST_TITLE = re.compile(r"\bRustGIS\b.*\(Module (?P<module>\d+)\)$")
SERIES_LINE = re.compile(r"^Series “.*”, module \d+: (?P<title>.+?)\.?$", re.MULTILINE)
CUT_LINK = re.compile(r"https?://\S*(?:\.\.\.|…)")
POINTER = "All links and credits: https://youtu.be/"
WORKERS = 2
# Exit status of a --all run that left some video unread.
INCOMPLETE = 3
# More videos than this vanishing at once means YouTube sent a partial list.
MAX_GONE = 5


def yt_dlp(*args):
    """Run yt-dlp and parse the JSON it prints.

    Args:
        *args: Command-line arguments for yt-dlp.

    Returns:
        The parsed JSON document.
    """
    command = ["yt-dlp"] if shutil.which("yt-dlp") else ["uvx", "yt-dlp"]
    result = subprocess.run(
        [*command, "--no-warnings", *args], check=True, stdout=subprocess.PIPE, text=True
    )
    return json.loads(result.stdout)


def slugify(title):
    """Turn a video title into a URL slug, leaving out "in RustGIS".

    Args:
        title: The video title, without its lesson number.

    Returns:
        A lowercase, hyphenated slug.
    """
    title = title.replace(" in RustGIS", "").replace("'", "")
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def unique_slug(title, taken, number):
    """Turn a title into a slug that is not taken yet.

    Args:
        title: The title.
        taken: The slugs already in use.
        number: The module or lesson number, added to a slug that is taken.

    Returns:
        The slug.
    """
    slug = slugify(title)
    return f"{slug}-{number}" if slug in taken else slug


def read_feed(query):
    """Read a YouTube feed, which describes up to 15 videos.

    Args:
        query: The feed's query string, which names a channel or a playlist.

    Returns:
        A dict of (description, upload date as YYYYMMDD) by video id.
    """
    with urlopen(f"{FEED}?{query}", timeout=30) as response:
        root = ET.fromstring(response.read())
    return {
        entry.findtext("yt:videoId", namespaces=FEED_NAMES): (
            entry.findtext("media:group/media:description", namespaces=FEED_NAMES),
            entry.findtext("atom:published", namespaces=FEED_NAMES)[:10].replace("-", ""),
        )
        for entry in root.iterfind("atom:entry", FEED_NAMES)
    }


def describe(video_id):
    """Read a video's description and upload date from its page.

    Args:
        video_id: The YouTube video id.

    Returns:
        A tuple of the description and the upload date as YYYYMMDD, or None if YouTube
        left them out. It cuts long links short for bots: the paragraphs with such links
        give way to a pointer to YouTube.
    """
    url = f"https://www.youtube.com/watch?v={video_id}"
    info = yt_dlp("-J", "--ignore-no-formats-error", url)
    description, published = info.get("description"), info.get("upload_date")
    if not description or not published:
        print(f"::warning::Skipped {url}: YouTube did not describe it")
        return None
    if CUT_LINK.search(description):
        print(f"::warning::Some links of {url} are missing: run the sync with --all later")
        paragraphs = [p for p in description.split("\n\n") if not CUT_LINK.search(p)]
        description = "\n\n".join([*paragraphs, POINTER + video_id])
    return description, published


def lesson_number(title):
    """Read the module and lesson numbers that end a title."""
    match = NUMBERED_TITLE.match(title)
    return int(match["module"]), int(match["lesson"])


def replaced_slug(listed, known, listings):
    """Find the slug of the video that a listed video replaces.

    Args:
        listed: The video as the channel lists it.
        known: The entries so far, by video id.
        listings: The videos the channel lists, by video id.

    Returns:
        The slug of the oldest other video with the same lesson number, or None.
    """
    number = lesson_number(listed["title"])
    olds = [
        v for i, v in known.items() if i != listed["id"] and (v["module"], v["lesson"]) == number
    ]
    return min(olds, key=lambda v: v["published"])["slug"] if olds else None


def renamed(entry, listed):
    """Tell whether the channel lists a known video under another title or number."""
    match = NUMBERED_TITLE.match(listed["title"])
    return (entry["title"], entry["module"], entry["lesson"]) != (
        match["title"],
        int(match["module"]),
        int(match["lesson"]),
    )


def unique_slugs(videos, before):
    """Give videos of one module that share a slug a number each, in place.

    The page that already had the URL keeps it, then a replacement that took it over, then a
    video that moved there. A number never takes a slug that another video holds.

    Args:
        videos: The entries to show.
        before: The (module, slug) of each video before this run, by video id.
    """

    def rank(video):
        was = before.get(video["id"])
        kept = was == (video["module"], video["slug"])
        return (0 if kept else 1 if was is None else 2, video["published"], video["id"])

    taken = {(v["module"], v["slug"]) for v in videos}
    owned = set()
    for video in sorted(videos, key=rank):
        module, slug = video["module"], video["slug"]
        if (module, slug) not in owned:
            owned.add((module, slug))
            continue
        number = 2
        while (module, f"{slug}-{number}") in taken:
            number += 1
        video["slug"] = f"{slug}-{number}"
        taken.add((module, video["slug"]))


def make_entry(listed, details, known, listings):
    """Build a video's entry for the data file.

    Args:
        listed: The video as the channel lists it.
        details: The video's description and upload date.
        known: The entries so far, by video id. A video keeps the slug it has there, so
            that its URL never changes; a new one takes the slug of the video it replaces.
        listings: The videos the channel lists, by video id.

    Returns:
        The entry.
    """
    match = NUMBERED_TITLE.match(listed["title"])
    slug = known.get(listed["id"], {}).get("slug") or replaced_slug(listed, known, listings)
    if not slug:
        taken = {v["slug"] for v in known.values() if v["module"] == int(match["module"])}
        slug = unique_slug(match["title"], taken, match["lesson"])
    return {
        "id": listed["id"],
        "module": int(match["module"]),
        "lesson": int(match["lesson"]),
        "slug": slug,
        "title": match["title"],
        "duration": int(listed["duration"]),
        "published": details[1],
        "description": details[0],
    }


def update_modules(modules, videos, playlists):
    """Add the modules that are missing and fill in the playlists that are.

    Args:
        modules: The entries of data/modules.json.
        videos: The entries of data/videos.json.
        playlists: The channel's RustGIS playlists, as yt-dlp lists them.

    Returns:
        The updated modules, in order.
    """
    by_number = {module["number"]: module for module in modules}
    for video in videos:
        if video["module"] not in by_number:
            series = SERIES_LINE.search(video["description"])
            title = series["title"] if series else f"Module {video['module']}"
            by_number[video["module"]] = {
                "number": video["module"],
                "slug": unique_slug(
                    title, {m["slug"] for m in by_number.values()}, video["module"]
                ),
                "title": title,
                "summary": f"RustGIS tutorials on this topic: {title}.",
                "playlist": None,
            }
    for playlist in playlists:
        module = by_number.get(int(PLAYLIST_TITLE.search(playlist["title"])["module"]))
        if module and not module["playlist"]:
            module["playlist"] = playlist["id"]
    return [by_number[number] for number in sorted(by_number)]


def main():
    """Update the data files with the channel's current RustGIS tutorials."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true", help="fetch every video again")
    parser.add_argument("--cache", type=Path, help="file that keeps the videos between CI runs")
    args = parser.parse_args()

    known = {}
    # The cache comes last, so that it wins over the committed file.
    for path in filter(None, (DATA, args.cache)):
        if path.exists():
            known.update({v["id"]: v for v in json.loads(path.read_text())})
    before = {i: (v["module"], v["slug"]) for i, v in known.items()}
    listed = {
        entry["id"]: entry
        for entry in yt_dlp("-J", "--flat-playlist", f"{CHANNEL}/videos")["entries"]
        if NUMBERED_TITLE.match(entry["title"])
    }
    gone = known.keys() - listed.keys()
    # A video without a length yet waits for a later run.
    wanted = [
        i
        for i in listed
        if listed[i]["duration"] and (args.all or i not in known or renamed(known[i], listed[i]))
    ]
    playlists = [
        p
        for p in yt_dlp("-J", "--flat-playlist", f"{CHANNEL}/playlists")["entries"]
        if PLAYLIST_TITLE.search(p["title"] or "")
    ]
    details = {}
    if wanted:
        feeds = [f"channel_id={CHANNEL_ID}", *(f"playlist_id={p['id']}" for p in playlists)]
        for feed in feeds:
            details.update(read_feed(feed))
    with ThreadPoolExecutor(WORKERS) as pool:
        older = [i for i in wanted if i not in details]
        details.update(zip(older, pool.map(describe, older)))
    # A cut description never replaces one that is already known.
    fetched = [
        i for i in wanted if details[i] and not (i in known and POINTER in details[i][0])
    ]
    for i in fetched:
        known[i] = make_entry(listed[i], details[i], known, listed)
    # Of two listed videos with one number, the page shows the one listed first (the newer).
    shown, seen = [], set()
    for i in listed:
        # The channel's number, so that a moved video that could not be read is not dropped.
        number = lesson_number(listed[i]["title"]) if i in known else None
        if number and number not in seen:
            seen.add(number)
            shown.append(known[i])
    # A video whose lesson number is still shown was replaced, not lost.
    numbers = {(v["module"], v["lesson"]) for v in shown}
    replaced = {i for i in gone if (known[i]["module"], known[i]["lesson"]) in numbers}
    lost = sorted(gone - replaced)
    if len(lost) > MAX_GONE:
        sys.exit(f"{len(lost)} known videos are not listed: {', '.join(lost)}")
    unique_slugs(shown, before)
    videos = sorted(shown, key=lambda v: (v["module"], v["lesson"]))
    text = json.dumps(videos, indent=2, ensure_ascii=False) + "\n"
    DATA.write_text(text)
    if args.cache:
        args.cache.parent.mkdir(parents=True, exist_ok=True)
        args.cache.write_text(text)

    modules = update_modules(json.loads(MODULES.read_text()), videos, playlists)
    MODULES.write_text(json.dumps(modules, indent=2, ensure_ascii=False) + "\n")
    print(f"{len(videos)} videos: {len(fetched)} of {len(wanted)} wanted ones fetched, {len(lost)} no longer listed, {len(replaced)} replaced")
    if args.all and len(fetched) < len(listed):
        sys.exit(INCOMPLETE)


if __name__ == "__main__":
    main()
