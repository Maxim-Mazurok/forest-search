import requests
import math
import json
import sys

# Official FCNSW REST API for Dedicated State Forests
REST_URL = "https://services2.arcgis.com/iCBB4zKDwkw2iwDD/arcgis/rest/services/NSW_Dedicated_State_Forests/FeatureServer/0/query"

def web_mercator_to_wgs84(x, y):
    lon = (x / 20037508.34) * 180
    lat = (math.atan(math.exp(y / 20037508.34 * math.pi)) * 360 / math.pi) - 90
    return lon, lat

def process_geometry(rings):
    all_points = []
    for ring in rings:
        for p in ring:
            all_points.append(web_mercator_to_wgs84(p[0], p[1]))

    if not all_points:
        return None

    lons = [p[0] for p in all_points]
    lats = [p[1] for p in all_points]

    min_lon, max_lon = min(lons), max(lons)
    min_lat, max_lat = min(lats), max(lats)

    center_lon = sum(lons) / len(lons)
    center_lat = sum(lats) / len(lats)

    return {
        "center": [center_lat, center_lon],
        "bbox": [min_lat, min_lon, max_lat, max_lon],
        "geometry": {
            "type": "Polygon",
            "coordinates": [[ [p[0], p[1]] for p in ring ] for ring in rings] # WGS84 coordinates for GeoJSON
        }
    }

def lookup_forest(name):
    print(f"Searching for '{name}'...")
    # Use UPPER() for case-insensitive search and LIKE for fuzzy matching
    params = {
        "where": f"SFName LIKE '%{name.upper()}%'",
        "outFields": "*",
        "f": "pjson",
        "returnGeometry": "true"
    }

    response = requests.get(REST_URL, params=params)
    if response.status_code != 200:
        print(f"Error: API returned status {response.status_code}")
        return None

    data = response.json()
    features = data.get("features", [])

    if not features:
        print("No forests found.")
        return None

    results = []
    for feat in features:
        attr = feat.get("attributes", {})
        geom = feat.get("geometry", {})
        processed = process_geometry(geom.get("rings", []))

        if processed:
            results.append({
                "name": attr.get("SFName"),
                "sf_no": attr.get("SFNo"),
                "center": processed["center"],
                "bbox": processed["bbox"],
                "geojson": {
                    "type": "Feature",
                    "properties": attr,
                    "geometry": {
                        "type": "Polygon",
                        "coordinates": [[ list(web_mercator_to_wgs84(p[0], p[1])) for p in ring ] for ring in geom.get("rings", [])]
                    }
                }
            })

    return results

if __name__ == "__main__":
    query = sys.argv[1] if len(sys.argv) > 1 else "CROFT"
    found = lookup_forest(query)
    if found:
        print(json.dumps(found, indent=2))
    else:
        print("Done.")
