---
description: "Find loose ends in a line layer with the mustNotHaveDangles topology rule: validate the streets, and click an error to zoom to the road whose end does not touch another."
image: https://i.ytimg.com/vi/yh0u4Sorlv4/maxresdefault.jpg
---

# Topology in lines: dangles

<div class="video-embed">
  <iframe src="https://www.youtube-nocookie.com/embed/yh0u4Sorlv4" title="Topology in lines in RustGIS: dangles" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

[Module 7: Editing](index.md) · Lesson 7.21 · 0:53 · 2026-12-27 · [Watch on YouTube](https://youtu.be/yh0u4Sorlv4)

Find loose ends in a line layer with the mustNotHaveDangles topology rule: validate the streets, and click an error to zoom to the road whose end does not touch another.

## In this video

- Topology Options opens the Editing pane at its topology section
- For lines I choose mustNotHaveDangles: no loose ends
- With the Vias layer and Add Rule, the rule is registered
- Validate finds 86 errors: roads whose end does not touch another
- I click the first error and Home's Zoom To takes me to that road
- The second error is another road with its end loose
- The Topology menu also repeats the check with Error Inspector
- The third error is reviewed the same way: select the road and Zoom To frames it

## Data and credits

Data in this video: La Candelaria, Bogotá. Streets from UAECD (Bogotá Cadastre) and IDECA, open map services at <https://serviciosgis.catastrobogota.gov.co/arcgis/rest/services> (queried 18 Dec 2026). The services declare no usage license.

Thanks to UAECD (Bogotá Cadastre) and IDECA for making these data open.

Made by Jose Gregorio Rincon, GIS Developer.<br>
LinkedIn: <https://www.linkedin.com/in/jgregoriorincon><br>
GitHub: <https://github.com/jgregoriorincon>
{ .made-by }
