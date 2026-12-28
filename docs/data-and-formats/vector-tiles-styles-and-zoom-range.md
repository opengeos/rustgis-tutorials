---
description: "Work with vector tiles in RustGIS: add them with a TileJSON address (which carries the tiles, zoom range and credit) or with a map style address, and set a minimum zoom to decide from which level a layer is drawn."
image: https://i.ytimg.com/vi/o8xs0VNSuXY/maxresdefault.jpg
---

# Vector tiles, styles and zoom range

<div class="video-embed">
  <iframe src="https://www.youtube-nocookie.com/embed/o8xs0VNSuXY" title="Vector tiles, styles and zoom range in RustGIS" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

[Module 2: Data and formats](index.md) · Lesson 2.12 · 0:58 · 2026-12-23 · [Watch on YouTube](https://youtu.be/o8xs0VNSuXY)

Work with vector tiles in RustGIS: add them with a TileJSON address (which carries the tiles, zoom range and credit) or with a map style address, and set a minimum zoom to decide from which level a layer is drawn.

## In this video

- A TileJSON is a small file that describes the service: tiles, zoom range, credit
- They are drawn in the built-in style
- The credit in the corner came from the TileJSON: you did not type it
- Or a style address: here a JSON map style, recognized on its own
- The style draws the map its own way
- Minimum zoom: from which level the layer is drawn
- Zoomed out, the topographic layer is not drawn yet
- Zoom in past the minimum and it appears
- TileJSON, styles and zoom range: you decide what shows, and when

## Data and credits

Online sources shown in this video: OpenTopoMap tiles (CC BY-SA), map data © OpenStreetMap contributors: <https://opentopomap.org>; OpenFreeMap vector tiles and styles, map data © OpenStreetMap contributors: <https://openfreemap.org>.

Thanks to the OpenStreetMap contributors, OpenTopoMap and OpenFreeMap for making these data open.

Made by Jose Gregorio Rincon, GIS Developer.<br>
LinkedIn: <https://www.linkedin.com/in/jgregoriorincon><br>
GitHub: <https://github.com/jgregoriorincon>
{ .made-by }
