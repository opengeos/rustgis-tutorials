---
description: "Measure and round with numeric functions: line_length in kilometers, area in hectares, perimeter in meters, round, clamp, scale_linear and abs. You will calculate the hectares of each lot into the table."
image: https://i.ytimg.com/vi/XfnaAcq1OuY/maxresdefault.jpg
---

# Numeric and measurement functions

<div class="video-embed">
  <iframe src="https://www.youtube-nocookie.com/embed/XfnaAcq1OuY" title="Numeric and measurement functions in RustGIS" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

[Module 6: Tables, selection and expressions](index.md) · Lesson 6.16 · 0:51 · 2026-12-25 · [Watch on YouTube](https://youtu.be/XfnaAcq1OuY)

Measure and round with numeric functions: line\_length in kilometers, area in hectares, perimeter in meters, round, clamp, scale\_linear and abs. You will calculate the hectares of each lot into the table.

## In this video

- round() rounds: superficie with 0 decimals
- clamp(low, x, high) keeps x between two limits: 100 and 1000
- scale\_linear() maps one range to another: 0 to 5000 onto a scale of 0 to 100
- On polygons, area('ha') measures each lot in hectares
- perimeter('m') measures the outline in meters
- abs() gives the value without sign: the distance from the height to 3
- With round(area('ha'), 3) calculated, the table shows each lot's hectares

## Data and credits

Data in this video: La Candelaria, Bogotá. Lots and streets from UAECD (Bogotá Cadastre) and IDECA, open map services at <https://serviciosgis.catastrobogota.gov.co/arcgis/rest/services> (queried 18 Dec 2026). The services declare no usage license.

Height is the number of floors × 3 m (estimated).

Thanks to UAECD (Bogotá Cadastre) and IDECA for making these data open.

Made by Jose Gregorio Rincon, GIS Developer.<br>
LinkedIn: <https://www.linkedin.com/in/jgregoriorincon><br>
GitHub: <https://github.com/jgregoriorincon>
{ .made-by }
