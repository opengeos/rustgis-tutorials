---
description: "Tell RustGIS which time zone a date-time column was written in. Convert a text column to date and time, choose America/Bogota from the column menu, and see how the same query selects different rows with and without a zone."
image: https://i.ytimg.com/vi/4sIgIU7ES7s/maxresdefault.jpg
---

# Time zone of a date-time field

<div class="video-embed">
  <iframe src="https://www.youtube-nocookie.com/embed/4sIgIU7ES7s" title="Time zone of a date-time field in RustGIS" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

[Module 6: Tables, selection and expressions](index.md) · Lesson 6.21 · 1:01 · 2026-12-28 · [Watch on YouTube](https://youtu.be/4sIgIU7ES7s)

Tell RustGIS which time zone a date-time column was written in. Convert a text column to date and time, choose America/Bogota from the column menu, and see how the same query selects different rows with and without a zone.

## In this video

- The column menu does not offer Time Zone yet
- Convert to Date and Time reads the text as ISO 8601
- With the column converted, the menu shows Time Zone
- With no zone chosen, the time is taken as UTC
- The query asks for readings from 12:00 at −05:00
- With no zone: 196 rows, those from 17:00 on
- You pick America/Bogota: same time, now with a zone
- The same query: 336 rows, from 12:00 on
- Layer Properties › Time offers the same list and this computer's zone

## Data and credits

Hourly air temperature of 28 automatic IDEAM stations in Cundinamarca for 20 Dec 2026, from Colombia's open data portal (<https://www.datos.gov.co>, dataset "Temperatura Ambiente del Aire", IDEAM, license CC BY-SA 4.0, queried 28 Dec 2026), as the portal serves it, not edited. The data are raw and not validated by IDEAM.

The source does not state the time zone of the times. America/Bogota is our own deduction: at one station (Medellín) the minimum falls around 05:00 and rises from 07:00, which fits Colombian local time and not UTC.

Thanks to IDEAM and Colombia's open data portal for making these data open.

Made by Jose Gregorio Rincon, GIS Developer.<br>
LinkedIn: <https://www.linkedin.com/in/jgregoriorincon><br>
GitHub: <https://github.com/jgregoriorincon>
{ .made-by }
