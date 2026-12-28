---
description: "Keep attribute values valid with domains and contingent values in Data Design: a coded domain refuses any value that is not in it, and contingent values record which combinations of fields are allowed."
image: https://i.ytimg.com/vi/7AIcQqdmWuo/maxresdefault.jpg
---

# Domains and Contingent Values

<div class="video-embed">
  <iframe src="https://www.youtube-nocookie.com/embed/7AIcQqdmWuo" title="Domains and Contingent Values in RustGIS" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

[Module 7: Editing](index.md) · Lesson 7.23 · 0:51 · 2026-12-27 · [Watch on YouTube](https://youtu.be/7AIcQqdmWuo)

Keep attribute values valid with domains and contingent values in Data Design: a coded domain refuses any value that is not in it, and contingent values record which combinations of fields are allowed.

## In this video

- A coded domain: pick the field and type code=description
- Set Domain saves it and lists it for the uso field
- Editing uso to “Industrial” is refused: it is not in the domain
- “Comercial” is in the domain and is accepted
- Contingent values fix which combinations are valid
- Three combinations of uso and pisos are recorded
- Comercial with 3 floors is not an allowed combination
- Residencial with 2 floors is, and the change is applied

## Data and credits

Data in this video: La Candelaria, Bogotá. Lots from UAECD (Bogotá Cadastre) and IDECA, open map services at <https://serviciosgis.catastrobogota.gov.co/arcgis/rest/services> (queried 18 Dec 2026). The services declare no usage license.

Lot use (“uso”) is the use code with the most built area in each lot, grouped by us from the UAECD/IDECA Object Catalogue (<https://ideca.gov.co/sites/default/files/CO_Uso_MR.pdf>). It comes from the IDECA test lot layer (<https://services1.arcgis.com/J5ltM0ovtzXUbp7B/ArcGIS/rest/services/lote/FeatureServer>, UAECD data) because the official layer (<https://serviciosgis.catastrobogota.gov.co/arcgis/rest/services/catastro/lote/MapServer>) was under maintenance; the official layer is the authoritative source.

Height is the number of floors × 3 m (estimated).

Thanks to UAECD (Bogotá Cadastre) and IDECA for making these data open.

Made by Jose Gregorio Rincon, GIS Developer.<br>
LinkedIn: <https://www.linkedin.com/in/jgregoriorincon><br>
GitHub: <https://github.com/jgregoriorincon>
{ .made-by }
