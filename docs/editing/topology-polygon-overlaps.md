---
description: "Check that polygons do not overlap with topology: add the mustNotOverlap rule to the lots layer, move a lot onto its neighbours, and Validate lists the errors; click one to select the lots involved."
image: https://i.ytimg.com/vi/1Yk_FP_5HnM/maxresdefault.jpg
---

# Topology: polygon overlaps

<div class="video-embed">
  <iframe src="https://www.youtube-nocookie.com/embed/1Yk_FP_5HnM" title="Topology in RustGIS: polygon overlaps" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

[Module 7: Editing](index.md) · Lesson 7.20 · 0:51 · 2026-12-27 · [Watch on YouTube](https://youtu.be/1Yk_FP_5HnM)

Check that polygons do not overlap with topology: add the mustNotOverlap rule to the lots layer, move a lot onto its neighbours, and Validate lists the errors; click one to select the lots involved.

## In this video

- There are five rules; for polygons, the first is mustNotOverlap
- I pick the Lotes layer, press Add Rule and the rule is registered
- To test it, I select a lot and move it 6 metres east
- The moved lot now runs over its neighbours
- Validate lists three errors, each with the numbers of the lots
- Clicking an error selects the two lots that overlap
- The second error involves the same moved lot and another neighbour
- The third repeats lot 5: all three errors come from the moved lot

## Data and credits

Data in this video: La Candelaria, Bogotá. Lots from UAECD (Bogotá Cadastre) and IDECA, open map services at <https://serviciosgis.catastrobogota.gov.co/arcgis/rest/services> (queried 18 Dec 2026). The services declare no usage license.

Thanks to UAECD (Bogotá Cadastre) and IDECA for making these data open.

Made by Jose Gregorio Rincon, GIS Developer.<br>
LinkedIn: <https://www.linkedin.com/in/jgregoriorincon><br>
GitHub: <https://github.com/jgregoriorincon>
{ .made-by }
