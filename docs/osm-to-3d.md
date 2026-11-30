# Real cities and terrain in 3D: Concept Studio OSM, blosm, BlenderGIS and the web routes

Markdown copy of https://vanipy.com/kaji/osm-to-3d/ . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 30 Nov 2026

Three tools that pull real-world map data into Blender: Concept Studio OSM (a paid Gumroad plugin, "no API key tapi bayar" - no API key, but it costs money), blosm (vvoovv/blosm) and BlenderGIS (domlysz/BlenderGIS). This note compares what each one actually does, what it costs and where it stops, plus the two web-native routes for when the goal is a 3D map on a page rather than a render.

**Proven vs not.** This is a desk review: none of the tools was installed or run. Every claim comes from the tools' own repos or store pages, read on 30 Nov 2026. Prices, features and API-key rules drift; check before buying or building on them.

## The three Blender plugins

**Concept Studio OSM - paid, no API key.** A commercial Blender add-on that imports real city terrain and buildings from OpenStreetMap data, positioned as "Real Terrain, Buildings, No API Key". $49, Blender 4.2 or newer, Mac and Windows only. The pitch is polish and speed. Closed commercial license. Stops at a Blender scene (renders/videos; glTF export is on you).

**blosm - free base, paid Pro.** Open-source (GPL v3, formerly Blender-OSM). Base version free (pay-what-you-want): OSM buildings (heights, floors, many roof shapes), roads/paths/railways as curves with real width, rivers, lakes, forests and vegetation as polygons, GPX tracks, and ~30 m terrain with buildings and roads projected onto it. Pro adds building materials/textures/UV-mapping, 3D trees and satellite imagery on the terrain. No API key for OSM data.

**BlenderGIS - free, the GIS swiss knife.** Free (GPL v3). Imports common GIS formats (shapefiles, raster images, GeoTIFF elevation, OSM XML) and drapes basemaps over a DEM. File-based elevation (e.g. SRTM GeoTIFFs) needs no account or key; its built-in web elevation service goes through OpenTopography, which has required a free API key since 2022. No automatic buildings.

## Side by side

| | Concept Studio OSM | blosm | BlenderGIS |
|---|---|---|---|
| Price | $49 | Free base; Pro paid | Free |
| License | Closed commercial | GPL v3 | GPL v3 |
| API key | None | None for OSM data | None for files; free key for web elevation |
| Buildings | Yes | Yes (textures/trees in Pro) | No |
| Terrain | Yes | Yes, ~30 m | Yes, from your DEM files |
| Platforms | Blender 4.2+, Mac/Windows | Blender, cross-platform | Blender, cross-platform |
| Output | Blender scene | Blender scene | Blender scene |

## If the goal is a 3D map on a web page instead

All three plugins end at a Blender scene. For an interactive 3D map in a browser, both serious routes are free with no API key:

- **three.js (MIT):** render your own elevation data as geometry - a heightfield mesh, or map cells extruded by real elevation, game-board style. Full control; you bring the data.
- **MapLibre GL JS (BSD) + free terrain tiles:** true 3D landscape with hillshade in the browser from free Terrain-RGB tiles (OpenFreeMap, no key), with your own vector overlays on top.

A Blender scene can reach the web as glTF, but that is a static model, not an interactive map.

## Limits and honest edges

- Nothing here was run; this is the tools' own documentation, not a hands-on test.
- ~30 m terrain resolution smooths out anything smaller than a hill; city realism comes from buildings, not terrain.
- Concept Studio OSM lists no Linux support.
- OpenTopography's free-key requirement dates from 2022 and could change; OSM's usage policy applies to bulk downloads.
- Prices as listed on 30 Nov 2026 and can change.

## Sources

- github.com/vvoovv/blosm - features, GPL v3, free base vs Pro split.
- github.com/domlysz/blendergis - GIS formats, OpenTopography key note.
- conceptstudio3d.gumroad.com/l/concept-studio-osm - $49, Blender 4.2+, Mac/Windows.
- maplibre.org 3D terrain example and openfreemap.org - free Terrain-RGB tiles, no key.

Desk review, 30 Nov 2026. Not sponsored; no affiliate links.
