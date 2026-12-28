---
description: "Hide the rows you do not need with a Definition Query: write a condition, see how many rows match, and the map and statistics use only those. Hidden rows are not selected by later queries until you clear the query."
image: https://i.ytimg.com/vi/M0OvNQZobdk/maxresdefault.jpg
---

# Definition Query: hiding rows

<div class="video-embed">
  <iframe src="https://www.youtube-nocookie.com/embed/M0OvNQZobdk" title="Definition Query in RustGIS: hiding rows" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

[Module 6: Tables, selection and expressions](index.md) · Lesson 6.12 · 0:56 · 2026-12-25 · [Watch on YouTube](https://youtu.be/M0OvNQZobdk)

Hide the rows you do not need with a Definition Query: write a condition, see how many rows match, and the map and statistics use only those. Hidden rows are not selected by later queries until you clear the query.

## In this video

- You write a condition and the window says how many rows match: 24 of 3,881
- Apply: the map draws only those 24 and the layer is renamed filtered
- The statistics count 24 rows and report 3,857 hidden
- Select By Attributes with superficie › 0 would match all 3,881 rows
- But on Apply it picks only 24: hidden rows are not selected
- Clear on Query brings the 3,881 rows back to the map
- With no query, the same condition picks all 3,881

## Data and credits

Data in this video: La Candelaria, Bogotá. Lots from UAECD (Bogotá Cadastre) and IDECA, open map services at <https://serviciosgis.catastrobogota.gov.co/arcgis/rest/services> (queried 18 Dec 2026). The services declare no usage license.

Lot use (“uso”) is the use code with the most built area in each lot, grouped by us from the UAECD/IDECA Object Catalogue (<https://ideca.gov.co/sites/default/files/CO_Uso_MR.pdf>). It comes from the IDECA test lot layer (<https://services1.arcgis.com/J5ltM0ovtzXUbp7B/ArcGIS/rest/services/lote/FeatureServer>, UAECD data) because the official layer (<https://serviciosgis.catastrobogota.gov.co/arcgis/rest/services/catastro/lote/MapServer>) was under maintenance; the official layer is the authoritative source.

Thanks to UAECD (Bogotá Cadastre) and IDECA for making these data open.

Made by Jose Gregorio Rincon, GIS Developer.<br>
LinkedIn: <https://www.linkedin.com/in/jgregoriorincon><br>
GitHub: <https://github.com/jgregoriorincon>
{ .made-by }
