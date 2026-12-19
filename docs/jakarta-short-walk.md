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

## The last mile by Gojek

A ten-minute walk leaves three quarters of the city out; the shortest ride Gojek sells closes most of that gap. It is four kilometres: Keputusan Menteri Perhubungan KP 667/2022 sets a minimum fare for the first four kilometres, charged as a minimum rather than a per-kilometre rate below that distance. In Zone II, Jakarta, Bogor, Depok, Tangerang and Bekasi, that minimum is Rp10,200 to Rp11,200. On top of it a rider pays Gojek's Rp2,000 application fee, and Gojek's own tariff illustration of 1 July 2026 puts a regular GoRide at Rp11,500 of travel plus that fee, Rp13,500 in total, with the cheap service at Rp9,000 after its promotion. So the shortest ride is four kilometres for about Rp11,000 to Rp13,500.

Four kilometres of riding is not four kilometres as the crow flies: over 20 random pairs of points in Jakarta between two and six kilometres apart, the driving route on OpenStreetMap's road network was 1.65 times the straight line at the median, so the shortest ride reaches about 2,424 m in a straight line from the station.

| Reach from the station                          | Straight line | Busway | MRT  | LRT  | Any of the three |
| ----------------------------------------------- | ------------- | ------ | ---- | ---- | ---------------- |
| a ten-minute walk                               | 552 m         | 23%    | 1.7% | 3.1% | 24%              |
| a fifteen-minute walk                           | 828 m         | 35%    | 3.5% | 6.3% | 38%              |
| a ten-minute walk, then the shortest Gojek ride | 2,976 m       | 78%    | 16%  | 34%  | 83%              |

With a ride attached the MRT's 16% and the LRT's 34% stop being curiosities: a station two and a half kilometres away is inside the shortest ride. The ride does not settle whether one comes, how long it takes or what surge does to the price, and the 1.65 factor comes from a car profile on the road network, which is a proxy for a motorbike.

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
- The Gojek ride is a price, not a promise: whether a driver takes a four-kilometre trip, how long it takes and what surge does are outside the page.

## Method

A grid of cells about 500 m across over Jakarta's bounding box; a cell is kept when its centre falls inside the boundary polygon and south of the coastline, which leaves 2,604 cells. For each kept cell and each mode, the distance to the nearest station of that mode is computed and compared with the straight-line radius for the walk length. Gap areas are the connected clusters of uncovered cells, sized at 0.25 km² per cell.
