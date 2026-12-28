---
description: "Relate layers in Data Design: choose the origin and destination layers and their key fields, create the relationship, then select a zone and use Select Related to mark the lots that belong to it."
image: https://i.ytimg.com/vi/lRTyIrpyId0/maxresdefault.jpg
---

# Relationships and Related Data

<div class="video-embed">
  <iframe src="https://www.youtube-nocookie.com/embed/lRTyIrpyId0" title="Relationships and Related Data in RustGIS" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

[Module 7: Editing](index.md) · Lesson 7.26 · 0:50 · 2026-12-27 · [Watch on YouTube](https://youtu.be/lRTyIrpyId0)

Relate layers in Data Design: choose the origin and destination layers and their key fields, create the relationship, then select a zone and use Select Related to mark the lots that belong to it.

## In this video

- The origin is Zonas and its key is the nombre field
- The destination is Lotes; now its key field is chosen
- The zone's nombre is joined to the lots' barrio, and it gets a name
- Relate creates the relationship, listed with Select Related
- I select a zone: Lourdes, in the south of the map
- Select Related marks the lots that belong to that zone
- It is also reached from the Data tab, under Related Data
- With another zone, Belen, the selection becomes its own lots

## Data and credits

Data in this video: La Candelaria, Bogotá. Lots and cadastral sectors from UAECD (Bogotá Cadastre) and IDECA, open map services at <https://serviciosgis.catastrobogota.gov.co/arcgis/rest/services> (queried 18 Dec 2026). The services declare no usage license.

Lot use (“uso”) is the use code with the most built area in each lot, grouped by us from the UAECD/IDECA Object Catalogue (<https://ideca.gov.co/sites/default/files/CO_Uso_MR.pdf>). It comes from the IDECA test lot layer (<https://services1.arcgis.com/J5ltM0ovtzXUbp7B/ArcGIS/rest/services/lote/FeatureServer>, UAECD data) because the official layer (<https://serviciosgis.catastrobogota.gov.co/arcgis/rest/services/catastro/lote/MapServer>) was under maintenance; the official layer is the authoritative source.

Thanks to UAECD (Bogotá Cadastre) and IDECA for making these data open.

Made by Jose Gregorio Rincon, GIS Developer.<br>
LinkedIn: <https://www.linkedin.com/in/jgregoriorincon><br>
GitHub: <https://github.com/jgregoriorincon>
{ .made-by }
