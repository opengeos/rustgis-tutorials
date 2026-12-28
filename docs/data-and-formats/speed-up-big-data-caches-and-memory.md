---
description: "Make your big data run faster in RustGIS. Learn to fill and empty the feature cache, turn on the automatic cache, manage the indexes of large Shapefiles and set a limit on the memory used when a whole layer is read."
image: https://i.ytimg.com/vi/k80wSy5rMf8/maxresdefault.jpg
---

# Speed up big data: caches and memory

<div class="video-embed">
  <iframe src="https://www.youtube-nocookie.com/embed/k80wSy5rMf8" title="Speed up big data in RustGIS: caches and memory" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

[Module 2: Data and formats](index.md) · Lesson 2.5 · 0:58 · 2026-12-23 · [Watch on YouTube](https://youtu.be/k80wSy5rMf8)

Make your big data run faster in RustGIS. Learn to fill and empty the feature cache, turn on the automatic cache, manage the indexes of large Shapefiles and set a limit on the memory used when a whole layer is read.

## In this video

- Fill prepares it right now
- Empty frees that space when you need it back
- Cancel stops a fill that is taking too long
- Auto Cache keeps it filled for you, so you never have to
- A large Shapefile builds an index the first time you open it; reopening reuses it
- Empty Index Cache frees that disk space; indexes are rebuilt when needed
- Whole-Read Memory limits what a layer read whole can use
- Automatic uses up to a quarter of your computer's memory
- Or type your own cap in MiB and press Apply
- It applies to the next reads that bring a whole layer into memory

## Data and credits

Synthetic sample data, made for this video (not real data): a sample table of cities.

Made by Jose Gregorio Rincon, GIS Developer.<br>
LinkedIn: <https://www.linkedin.com/in/jgregoriorincon><br>
GitHub: <https://github.com/jgregoriorincon>
{ .made-by }
