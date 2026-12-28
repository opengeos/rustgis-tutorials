---
description: "Validate and calculate values on every edit with attribute rules: add a constraint with an SQL condition, add a calculation that fills a field from an expression, and try both by editing a lot."
image: https://i.ytimg.com/vi/QFgoJmOEVro/maxresdefault.jpg
---

# Attribute Rules

<div class="video-embed">
  <iframe src="https://www.youtube-nocookie.com/embed/QFgoJmOEVro" title="Attribute Rules in RustGIS" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

[Module 7: Editing](index.md) · Lesson 7.25 · 0:51 · 2026-12-27 · [Watch on YouTube](https://youtu.be/QFgoJmOEVro)

Validate and calculate values on every edit with attribute rules: add a constraint with an SQL condition, add a calculation that fills a field from an expression, and try both by editing a lot.

## In this video

- A constraint: a name and a SQL condition that must hold
- Add registers it with a ✓ mark beside its condition
- With Calculation, the rule assigns an expression's result to a field
- The layer now has two rules: one validates and one calculates
- I open the attribute table to try them on a lot
- I change the lot's floors from 3 to 4
- The calculation rule updates the height itself: 4 floors make 12
- With 11 floors the height would pass 30 and the edit is refused

## Data and credits

Data in this video: La Candelaria, Bogotá. Lots from UAECD (Bogotá Cadastre) and IDECA, open map services at <https://serviciosgis.catastrobogota.gov.co/arcgis/rest/services> (queried 18 Dec 2026). The services declare no usage license.

Height is the number of floors × 3 m (estimated).

Thanks to UAECD (Bogotá Cadastre) and IDECA for making these data open.

Made by Jose Gregorio Rincon, GIS Developer.<br>
LinkedIn: <https://www.linkedin.com/in/jgregoriorincon><br>
GitHub: <https://github.com/jgregoriorincon>
{ .made-by }
