---
description: "Rotate and scale a selected feature from the Editing pane: rotate by degrees clockwise about its center, scale by a factor, and undo each step. With several lots selected, each turns about its own center."
image: https://i.ytimg.com/vi/u-36eMRO5Gk/maxresdefault.jpg
---

# Rotate and Scale

<div class="video-embed">
  <iframe src="https://www.youtube-nocookie.com/embed/u-36eMRO5Gk" title="Rotate and Scale in RustGIS" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

[Module 7: Editing](index.md) · Lesson 7.15 · 0:50 · 2026-12-27 · [Watch on YouTube](https://youtu.be/u-36eMRO5Gk)

Rotate and scale a selected feature from the Editing pane: rotate by degrees clockwise about its center, scale by a factor, and undo each step. With several lots selected, each turns about its own center.

## In this video

- Rotate takes degrees, clockwise: here 40
- The lot turns about its own centre
- After an Undo, Scale takes a factor: 1.6 times
- It grows from its centre and keeps its shape
- Each operation is one step: Undo returns to the previous size
- With two neighbouring lots selected, each one turns about its own centre
- So when they turn, they come apart at the corner they shared
- To move them together use Move, or Shared Vertices

## Data and credits

Data in this video: La Candelaria, Bogotá. Lots from UAECD (Bogotá Cadastre) and IDECA, open map services at <https://serviciosgis.catastrobogota.gov.co/arcgis/rest/services> (queried 18 Dec 2026). The services declare no usage license.

Lot use (“uso”) is the use code with the most built area in each lot, grouped by us from the UAECD/IDECA Object Catalogue (<https://ideca.gov.co/sites/default/files/CO_Uso_MR.pdf>). It comes from the IDECA test lot layer (<https://services1.arcgis.com/J5ltM0ovtzXUbp7B/ArcGIS/rest/services/lote/FeatureServer>, UAECD data) because the official layer (<https://serviciosgis.catastrobogota.gov.co/arcgis/rest/services/catastro/lote/MapServer>) was under maintenance; the official layer is the authoritative source.

Thanks to UAECD (Bogotá Cadastre) and IDECA for making these data open.

Made by Jose Gregorio Rincon, GIS Developer.<br>
LinkedIn: <https://www.linkedin.com/in/jgregoriorincon><br>
GitHub: <https://github.com/jgregoriorincon>
{ .made-by }
