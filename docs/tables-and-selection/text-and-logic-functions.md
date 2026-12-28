---
description: "Clean and combine text with functions in the field calculator: upper, coalesce for empty values, if for a condition, concat, substr, replace and trim. You will see how a || with an empty field can empty the whole result, and how coalesce fixes it."
image: https://i.ytimg.com/vi/8v1jOqQFKl0/maxresdefault.jpg
---

# Text and logic functions

<div class="video-embed">
  <iframe src="https://www.youtube-nocookie.com/embed/8v1jOqQFKl0" title="Text and logic functions in RustGIS" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

[Module 6: Tables, selection and expressions](index.md) · Lesson 6.15 · 0:50 · 2026-12-25 · [Watch on YouTube](https://youtu.be/8v1jOqQFKl0)

Clean and combine text with functions in the field calculator: upper, coalesce for empty values, if for a condition, concat, substr, replace and trim. You will see how a || with an empty field can empty the whole result, and how coalesce fixes it.

## In this video

- coalesce() replaces the empty value: the third lot becomes Sin uso
- if() chooses by a condition: Alto from 2 floors up, otherwise Bajo
- concat() joins texts, and treats an empty field as empty text
- substr() cuts a text: the first 6 characters of the code
- replace() swaps one part of a text for another
- trim() removes spaces. Careful: with || an empty field makes the whole result empty
- With coalesce() applied, the etiqueta field no longer has empty values

## Data and credits

Data in this video: La Candelaria, Bogotá. Lots from UAECD (Bogotá Cadastre) and IDECA, open map services at <https://serviciosgis.catastrobogota.gov.co/arcgis/rest/services> (queried 18 Dec 2026). The services declare no usage license.

Lot use (“uso”) is the use code with the most built area in each lot, grouped by us from the UAECD/IDECA Object Catalogue (<https://ideca.gov.co/sites/default/files/CO_Uso_MR.pdf>). It comes from the IDECA test lot layer (<https://services1.arcgis.com/J5ltM0ovtzXUbp7B/ArcGIS/rest/services/lote/FeatureServer>, UAECD data) because the official layer (<https://serviciosgis.catastrobogota.gov.co/arcgis/rest/services/catastro/lote/MapServer>) was under maintenance; the official layer is the authoritative source.

Height is the number of floors × 3 m (estimated).

Thanks to UAECD (Bogotá Cadastre) and IDECA for making these data open.

Made by Jose Gregorio Rincon, GIS Developer.<br>
LinkedIn: <https://www.linkedin.com/in/jgregoriorincon><br>
GitHub: <https://github.com/jgregoriorincon>
{ .made-by }
