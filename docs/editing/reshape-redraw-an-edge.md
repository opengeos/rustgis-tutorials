---
description: "Redraw one edge of a feature with Reshape: draw a line that leaves the edge and comes back to it, and the stretch between the crossings is replaced. A line that goes into the lot makes a notch."
image: https://i.ytimg.com/vi/QOkfHPTj7hs/maxresdefault.jpg
---

# Reshape: redraw an edge

<div class="video-embed">
  <iframe src="https://www.youtube-nocookie.com/embed/QOkfHPTj7hs" title="Reshape in RustGIS: redraw an edge" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

[Module 7: Editing](index.md) · Lesson 7.17 · 0:50 · 2026-12-27 · [Watch on YouTube](https://youtu.be/QOkfHPTj7hs)

Redraw one edge of a feature with Reshape: draw a line that leaves the edge and comes back to it, and the stretch between the crossings is replaced. A line that goes into the lot makes a notch.

## In this video

- It is activated in the Editing pane and waits for a line
- The line leaves the lot's edge and comes back to it
- Double-click: the stretch between the crossings is replaced by the line
- The new vertices follow the line I drew
- Undo leaves it as it was
- If the line goes into the lot, the result is a notch
- It always keeps the larger of the two possible shapes
- Each Reshape is a single Undo step

## Data and credits

Data in this video: La Candelaria, Bogotá. Lots from UAECD (Bogotá Cadastre) and IDECA, open map services at <https://serviciosgis.catastrobogota.gov.co/arcgis/rest/services> (queried 18 Dec 2026). The services declare no usage license.

Thanks to UAECD (Bogotá Cadastre) and IDECA for making these data open.

Made by Jose Gregorio Rincon, GIS Developer.<br>
LinkedIn: <https://www.linkedin.com/in/jgregoriorincon><br>
GitHub: <https://github.com/jgregoriorincon>
{ .made-by }
