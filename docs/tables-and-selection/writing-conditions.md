---
description: "Write conditions that work: compare a field with a value, combine with AND and OR, use LIKE with %, IN with a list, IS NULL for empty fields and NOT to negate. An incomplete condition is flagged in red and will not apply."
image: https://i.ytimg.com/vi/PIcDYE746qQ/maxresdefault.jpg
---

# Writing conditions

<div class="video-embed">
  <iframe src="https://www.youtube-nocookie.com/embed/PIcDYE746qQ" title="Writing conditions in RustGIS" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

[Module 6: Tables, selection and expressions](index.md) · Lesson 6.13 · 0:52 · 2026-12-25 · [Watch on YouTube](https://youtu.be/PIcDYE746qQ)

Write conditions that work: compare a field with a value, combine with AND and OR, use LIKE with %, IN with a list, IS NULL for empty fields and NOT to negate. An incomplete condition is flagged in red and will not apply.

## In this video

- AND requires both conditions at once: 347 rows
- OR accepts either one, and LIKE with % matches the start of the text
- IN compares against a list of values: 420 rows
- IS NULL finds the empty fields: 570 lots with no use
- NOT negates the condition that follows it: 131 rows
- If the condition is incomplete, the window says so in red and will not apply
- With a valid condition, Apply picks the 347 rows on the map

## Data and credits

Data in this video: La Candelaria, Bogotá. Lots from UAECD (Bogotá Cadastre) and IDECA, open map services at <https://serviciosgis.catastrobogota.gov.co/arcgis/rest/services> (queried 18 Dec 2026). The services declare no usage license.

Lot use (“uso”) is the use code with the most built area in each lot, grouped by us from the UAECD/IDECA Object Catalogue (<https://ideca.gov.co/sites/default/files/CO_Uso_MR.pdf>). It comes from the IDECA test lot layer (<https://services1.arcgis.com/J5ltM0ovtzXUbp7B/ArcGIS/rest/services/lote/FeatureServer>, UAECD data) because the official layer (<https://serviciosgis.catastrobogota.gov.co/arcgis/rest/services/catastro/lote/MapServer>) was under maintenance; the official layer is the authoritative source.

Height is the number of floors × 3 m (estimated).

Thanks to UAECD (Bogotá Cadastre) and IDECA for making these data open.

Made by Jose Gregorio Rincon, GIS Developer.<br>
LinkedIn: <https://www.linkedin.com/in/jgregoriorincon><br>
GitHub: <https://github.com/jgregoriorincon>
{ .made-by }
