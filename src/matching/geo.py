from math import radians, cos, sin, asin, sqrt

EARTH_RADIUS_M = 6371000 # in meters

def haversine_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """
    Calculate the haversine distance between two points
    on the earth (necessary for calculating distances between latitude/longitude coordinates).
    """
    # convert decimal degrees to radians
    lat1, lon1, lat2, lon2 = radians(lat1), radians(lon1), radians(lat2), radians(lon2)

    # haversine formula
    dlon = lon2 - lon1
    dlat = lat2 - lat1
    a = sin(dlat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
    c = 2 * asin(sqrt(a))
    return EARTH_RADIUS_M * c

def heading_difference(
    heading1: float,
    heading2: float
) -> float:
    """Calculate the smallest angular difference between headings."""

    diff = abs(heading1 - heading2) % 360
    return min(diff, 360 - diff)
