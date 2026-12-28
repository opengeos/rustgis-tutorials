---
description: "Undo and redo changes with the arrows at the top left, and read Undo History, which lists every step of the project and marks the current state."
image: https://i.ytimg.com/vi/bE_oPpvNwv0/maxresdefault.jpg
---

# Undo, Redo and Undo History

<div class="video-embed">
  <iframe src="https://www.youtube-nocookie.com/embed/bE_oPpvNwv0" title="Undo, Redo and Undo History in RustGIS" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

[Module 7: Editing](index.md) · Lesson 7.5 · 0:51 · 2026-12-27 · [Watch on YouTube](https://youtu.be/bE_oPpvNwv0)

Undo and redo changes with the arrows at the top left, and read Undo History, which lists every step of the project and marks the current state.

## In this video

- First edit: “Comercial” in the first lot's uso
- Second edit: “Residencial” in the next lot
- Third edit: “Otros” in the third lot
- Undo, at the top left, reverses the last one: the third uso is empty
- Redo brings it back: it reads “Otros” again
- Undo History lists every project step and marks the current state
- Choosing a row jumps to that state: only the first edit remains
- The newer rows stay above, so they can be redone

## Data and credits

Data in this video: La Candelaria, Bogotá. Lots from UAECD (Bogotá Cadastre) and IDECA, open map services at <https://serviciosgis.catastrobogota.gov.co/arcgis/rest/services> (queried 18 Dec 2026). The services declare no usage license.

Lot use (“uso”) is the use code with the most built area in each lot, grouped by us from the UAECD/IDECA Object Catalogue (<https://ideca.gov.co/sites/default/files/CO_Uso_MR.pdf>). It comes from the IDECA test lot layer (<https://services1.arcgis.com/J5ltM0ovtzXUbp7B/ArcGIS/rest/services/lote/FeatureServer>, UAECD data) because the official layer (<https://serviciosgis.catastrobogota.gov.co/arcgis/rest/services/catastro/lote/MapServer>) was under maintenance; the official layer is the authoritative source.

Thanks to UAECD (Bogotá Cadastre) and IDECA for making these data open.

Made by Jose Gregorio Rincon, GIS Developer.<br>
LinkedIn: <https://www.linkedin.com/in/jgregoriorincon><br>
GitHub: <https://github.com/jgregoriorincon>
{ .made-by }
