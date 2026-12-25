"""Refresh data/videos.json from the RustGIS tutorials on the TerraPipe channel.

Needs yt-dlp on PATH, or uv to run it with. Only videos missing from the data file
are fetched; pass --all to fetch every video again.
"""

import argparse
import json
import re
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

CHANNEL = "https://www.youtube.com/@TerraPipe/videos"
DATA = Path(__file__).resolve().parent.parent / "data" / "videos.json"
NUMBERED_TITLE = re.compile(r"^(?P<title>.*RustGIS.*?)\s*\((?P<module>\d+)\.(?P<lesson>\d+)\)$")
WORKERS = 4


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


def fetch(video_id, slug=None):
    """Fetch one video's metadata.

    Args:
        video_id: The YouTube video id.
        slug: The slug the video already has, kept so that its URL never changes.

    Returns:
        The video's entry for the data file.
    """
    info = yt_dlp(
        "-J", "--ignore-no-formats-error", f"https://www.youtube.com/watch?v={video_id}"
    )
    match = NUMBERED_TITLE.match(info["title"])
    return {
        "id": video_id,
        "module": int(match["module"]),
        "lesson": int(match["lesson"]),
        "slug": slug or slugify(match["title"]),
        "title": match["title"],
        "duration": info["duration"],
        "published": info["upload_date"],
        "description": info["description"],
    }


def main():
    """Update the data file with the channel's current RustGIS tutorials."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true", help="fetch every video again")
    args = parser.parse_args()

    known = {v["id"]: v for v in json.loads(DATA.read_text())} if DATA.exists() else {}
    listed = [
        entry["id"]
        for entry in yt_dlp("-J", "--flat-playlist", CHANNEL)["entries"]
        if NUMBERED_TITLE.match(entry["title"])
    ]
    wanted = [i for i in listed if args.all or i not in known]
    with ThreadPoolExecutor(WORKERS) as pool:
        fetched = pool.map(lambda i: fetch(i, known.get(i, {}).get("slug")), wanted)
        known.update({video["id"]: video for video in fetched})

    gone = known.keys() - set(listed)
    videos = sorted(
        (v for i, v in known.items() if i not in gone), key=lambda v: (v["module"], v["lesson"])
    )
    DATA.write_text(json.dumps(videos, indent=2, ensure_ascii=False) + "\n")
    print(f"{len(videos)} videos: {len(wanted)} fetched, {len(gone)} no longer listed")


if __name__ == "__main__":
    main()
