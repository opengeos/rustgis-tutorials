---
description: "Select and filter a table with no map using one command per line in the Script pane: pick rows with a where condition, run Summary Statistics on the selection, and hide rows with a definition query."
image: https://i.ytimg.com/vi/7C_uKXZg9F4/maxresdefault.jpg
---

# Selecting and filtering a table with no map

<div class="video-embed">
  <iframe src="https://www.youtube-nocookie.com/embed/7C_uKXZg9F4" title="Selecting and filtering a table with no map in RustGIS" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

[Module 6: Tables, selection and expressions](index.md) · Lesson 6.20 · 0:56 · 2026-12-25 · [Watch on YouTube](https://youtu.be/7C_uKXZg9F4)

Select and filter a table with no map using one command per line in the Script pane: pick rows with a where condition, run Summary Statistics on the selection, and hide rows with a definition query.

## In this video

- select.byAttributes with table and where picks rows of the Predios table
- Run: 11 of the 12 rows meet area\_construida › area\_terreno
- Summary Statistics sums area\_terreno of the Predios table
- The tool read only the selection: FREQUENCY 11, sum 4,952.9
- layer.definitionQuery hides rows of the table: area\_terreno ›= 200
- Run: the query is now set on the table
- Now it reads only rows meeting both query and selection: 6 rows, 4,527.3

## Data and credits

Predios table: twelve real properties of La Candelaria (address, qualification date, areas), from the Predio table of the IDECA test lot layer (<https://services1.arcgis.com/J5ltM0ovtzXUbp7B/ArcGIS/rest/services/lote/FeatureServer>, UAECD data, queried 18 Dec 2026). The date is text on purpose, to convert it in the video. No owner data.

Thanks to UAECD (Bogotá Cadastre) and IDECA for making these data open.

Made by Jose Gregorio Rincon, GIS Developer.<br>
LinkedIn: <https://www.linkedin.com/in/jgregoriorincon><br>
GitHub: <https://github.com/jgregoriorincon>
{ .made-by }
