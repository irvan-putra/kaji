# Jakarta by short walk: what the busway, MRT and LRT reach

Sources: TransJakarta's GTFS feed (<https://gtfs.transjakarta.co.id/files/file_gtfs.zip>, downloaded 19 December 2026) for the busway stations; OpenStreetMap for the MRT and LRT station nodes, the coastline and the city boundary; Nominatim for the boundary polygon and the area names; OpenStreetMap's foot routing for the 24 walks that turn a walk length into a straight-line radius. Irvan asked for the page on 19 December 2026.

Page: <https://vanipy.com/kaji/jakarta-short-walk/>

## Short version

About a quarter of Jakarta, 24%, is within a ten-minute walk of a TransJakarta busway stop, an MRT station or an LRT station. The busway does nearly all of it: 23% of the city on its own, against 1.7% for the MRT and 3.1% for the LRT. Three areas hold most of the rest: Pasar Rebo and the south-east, Kembangan and the west, and Cilincing and the north-east.

## What a short walk means

Ten minutes at an ordinary pace is about 800 m of walking. The map draws a straight-line radius that stands for those 800 m rather than routing every walk, and the conversion is measured: for 24 walks routed in Jakarta on 19 December 2026, from a place to its nearest busway stop on OpenStreetMap's foot paths, the street distance was 1.45 times the straight line at the median, with the middle half between 1.34 and 1.54. So 800 m on the street is about 550 m in a straight line, and the circles are 552 m.

## Coverage by mode and walk length

Shares of 2,604 cells of about 500 m across, about 651 km², whose centre falls inside Jakarta's boundary and on land. A cell counts as covered when a station of that mode is within the straight-line radius of its centre.

| Walk   | On the street | Straight line | Busway | MRT  | LRT  | Any of the three |
| ------ | ------------- | ------------- | ------ | ---- | ---- | ---------------- |
| 5 min  | about 400 m   | 276 m         | 8%     | 0.3% | 0.9% | 8%               |
| 10 min | about 800 m   | 552 m         | 23%    | 1.7% | 3.1% | 24%              |
| 15 min | about 1,200 m | 828 m         | 35%    | 3.5% | 6.3% | 38%              |

Station counts: 252 busway stations, from the routes the operator's feed files as BRT; 13 MRT stations, Lebak Bulus to Bundaran HI; 27 LRT stations, LRT Jakarta and LRT Jabodebek together.

## Where nothing reaches

Three areas hold most of the 76% of Jakarta that no station of the three reaches within a ten-minute walk. The names are what a reverse lookup of each area's centre returns, not a district boundary.

- Pasar Rebo and the south-east, around -6.295, 106.857, about 190 km²: the wedge between the Ciliwung and the Jagorawi toll road out to the Depok border, Pasar Minggu, Jagakarsa, Ciracas, Cipayung. No busway corridor runs through it and the LRT Jabodebek only clips its eastern edge.
- Kembangan and the west, around -6.162, 106.749, about 135 km²: west of the outer ring road, Kembangan, Kebon Jeruk, Srengseng, Meruya, out towards Tangerang.
- Cilincing and the north-east, around -6.152, 106.921, about 130 km²: the port and industrial edge, Cilincing, Sukapura, Marunda, Rorotan, Cakung.

The rest is small pockets: Tebet and the blocks between corridors 5, 6 and 7, about 8 km², the stretch between Kalibata and Pasar Minggu, and the land inside the Pluit and Ancol reclamation that the coast mask still counts.

## What this leaves out

- Mikrotrans, the JAK.xx angkot routes, and TransJakarta's non-busway buses are not counted. They reach far more of the city than the busway, in smaller vehicles and at lower frequency; counting them would paint nearly the whole city as covered. The 3D print shops page measures them separately.
- KRL is not counted. It has stations inside several of the areas marked as gaps.
- A station is not a service: nothing here counts frequency, hours or crowding.
- The circles are not isochrones. A river, a toll road or a rail line without a crossing can put a station inside the circle and a long walk outside it. About half of the real walks are longer than the circle suggests.
- The sea mask is a coastline, not a land survey.
- MRT is the north-south line as it runs today; lines under construction are not in the station data.

## Method

A grid of cells about 500 m across over Jakarta's bounding box; a cell is kept when its centre falls inside the boundary polygon and south of the coastline, which leaves 2,604 cells. For each kept cell and each mode, the distance to the nearest station of that mode is computed and compared with the straight-line radius for the walk length. Gap areas are the connected clusters of uncovered cells, sized at 0.25 km² per cell.
