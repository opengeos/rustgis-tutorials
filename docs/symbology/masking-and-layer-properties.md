---
description: "Limit where a layer is drawn in RustGIS with Masking: show streets only inside a polygon layer, or show a layer only where a raster is above a value. Then review Layer Properties: Source, Display, Query and Time."
image: https://i.ytimg.com/vi/1wgi0cTP2MU/maxresdefault.jpg
---

# Masking and layer properties

<div class="video-embed">
  <iframe src="https://www.youtube-nocookie.com/embed/1wgi0cTP2MU" title="Masking and layer properties in RustGIS" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

[Module 4: Symbology](index.md) · Lesson 4.12 · 0:58 · 2026-12-24 · [Watch on YouTube](https://youtu.be/1wgi0cTP2MU)

Limit where a layer is drawn in RustGIS with Masking: show streets only inside a polygon layer, or show a layer only where a raster is above a value. Then review Layer Properties: Source, Display, Query and Time.

## In this video

- Masking shows a layer only inside another layer's polygons
- Pick the polygon layer and the streets show only inside it
- With a raster, the mask uses a range of its values
- Type the minimum and press Mask by Values
- The barrios show only where the terrain is above that value
- Layer Properties gathers the layer's settings in one pane
- Source: where the layer comes from, its fields and extent
- Display: scale, transparency, mask and extrusion
- Query: the SQL clause the features must match
- Time: binds the layer to the time slider by a date field

## Data and credits

Data in this video: La Candelaria, Bogotá. Lots, streets and cadastral sectors from UAECD (Bogotá Cadastre) and IDECA, open map services at <https://serviciosgis.catastrobogota.gov.co/arcgis/rest/services> (queried 18 Dec 2026). The services declare no usage license.

Height is the number of floors × 3 m (estimated).

Computed or edited by us from that data: the relief grid, interpolated from the UAECD contour lines and the mask polygon (drawn by us).

Thanks to UAECD (Bogotá Cadastre) and IDECA for making these data open.

Made by Jose Gregorio Rincon, GIS Developer.<br>
LinkedIn: <https://www.linkedin.com/in/jgregoriorincon><br>
GitHub: <https://github.com/jgregoriorincon>
{ .made-by }
