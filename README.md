# NSW Forest Search

A small browser app for searching NSW State Forests and viewing their boundaries on a map. It queries the Forestry Corporation NSW ArcGIS service directly; the page is static and needs no server-side runtime.

## Use

Open `index.html` in a browser, enter part of a forest name, and press Enter or select **Search**. Results show the forest number, map location, and boundary extent.

The map uses [Leaflet](https://leafletjs.com/) and OpenStreetMap tiles. Forest data comes from the [FCNSW Dedicated State Forests ArcGIS service](https://services2.arcgis.com/iCBB4zKDwkw2iwDD/arcgis/rest/services/NSW_Dedicated_State_Forests/FeatureServer/0).

## GitHub Pages

The site is published from the repository root at <https://maxim-mazurok.github.io/forest-search/>.
