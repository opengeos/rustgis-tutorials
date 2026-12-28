# RustGIS Tutorials

The source of [tutorials.rustgis.app](https://tutorials.rustgis.app): short video tutorials for
[RustGIS](https://rustgis.app) from the [TerraPipe](https://www.youtube.com/@TerraPipe) YouTube
channel, with a page for each video. Built with [Zensical](https://zensical.org).

## Preview the site

```bash
uv venv
uv pip install -r requirements_docs.txt
uv run --no-project zensical serve
```

## New videos

The `docs` workflow looks for new videos every day and whenever `main` changes, and adds them to the
published site without committing them. To bring the repository up to date as well, run:

```bash
python scripts/sync_videos.py   # fetch new videos into data/videos.json
python scripts/build_pages.py   # rewrite the pages and the navigation
```

The sync picks up channel videos whose title mentions RustGIS and ends in a lesson number, such as
`(6.17)`. It needs [yt-dlp](https://github.com/yt-dlp/yt-dlp) or uv. It fetches only videos that
are missing or whose title or lesson number changed; add `--all` to refresh the others too. The
workflow does that once, two days after each RustGIS release, so a changed description reaches
the site then. If some video cannot be read, the next run tries again.

A video that replaces another one (same lesson number) takes over the old page's slug, so its URL
stays, and the old video is dropped from the site.

A new module is added to `data/modules.json` with a plain title and summary, which you can then
edit. The pages in `docs/` and the tutorials in the `zensical.toml` navigation are generated, so
edit the files in `data/` or `scripts/build_pages.py` instead.

Merging to `main` publishes the site to GitHub Pages.
