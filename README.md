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

## Add new videos

```bash
python scripts/sync_videos.py   # fetch new videos into data/videos.json
python scripts/build_pages.py   # rewrite the pages and the navigation
```

The sync picks up channel videos whose title mentions RustGIS and ends in a lesson number, such as
`(6.17)`. It needs [yt-dlp](https://github.com/yt-dlp/yt-dlp) or uv. Add `--all` to refresh the
videos already listed too.

The pages in `docs/` and the tutorials in the `zensical.toml` navigation are generated, so edit
`data/modules.json`, `data/videos.json` or `scripts/build_pages.py` instead. A new module needs an
entry in `data/modules.json`.

Merging to `main` publishes the site to GitHub Pages.
