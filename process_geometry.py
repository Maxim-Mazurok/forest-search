import math

def web_mercator_to_wgs84(x, y):
    lon = (x / 20037508.34) * 180
    lat = (math.atan(math.exp(y / 20037508.34 * math.pi)) * 360 / math.pi) - 90
    return lon, lat

def process_geometry(rings):
    all_points = []
    for ring in rings:
        for p in ring:
            all_points.append(web_mercator_to_wgs84(p[0], p[1]))

    lons = [p[0] for p in all_points]
    lats = [p[1] for p in all_points]

    min_lon, max_lon = min(lons), max(lons)
    min_lat, max_lat = min(lats), max(lats)

    center_lon = sum(lons) / len(lons)
    center_lat = sum(lats) / len(lats)

    return {
        "center": (center_lat, center_lon),
        "bbox": [min_lat, min_lon, max_lat, max_lon]
    }

# Croft Knoll Data (from previous query)
croft_knoll_rings = [
    [
        [16879875.1441365, -3638707.96251273],
        [16879927.8054933, -3638958.07994288],
        [16879903.0591471, -3638953.93916682],
        [16878731.9290573, -3638757.95899405],
        [16878767.1762702, -3638531.04811561],
        [16878590.0633433, -3638501.89257357],
        [16878124.9737167, -3638425.31918756],
        [16878279.5326337, -3637492.233464],
        [16878736.926787, -3637567.44729378],
        [16879667.2183137, -3637720.37203094],
        [16879716.1045444, -3637952.57291622],
        [16879771.8022001, -3638217.12194769],
        [16879806.4381682, -3638381.63414524],
        [16879819.744189, -3638444.8302917],
        [16879821.9708127, -3638455.40680969],
        [16879832.3176392, -3638504.54892105],
        [16879837.4907352, -3638529.12534552],
        [16879875.1441365, -3638707.96251273]
    ]
]

result = process_geometry(croft_knoll_rings)
print(f"Croft Knoll Center: {result['center']}")
print(f"Croft Knoll BBox: {result['bbox']}")
