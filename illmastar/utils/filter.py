import math
from shapely.geometry import LineString
def is_lines_collision(line1, line2):
    # Extract point coordinates
    x1, y1 = line1[0]
    x2, y2 = line1[1]
    x3, y3 = line2[0]
    x4, y4 = line2[1]

    # Compute the cross product to determine the relative side of a point w.r.t. a segment
    def cross_product(px, py, qx, qy, rx, ry):
        return (qy - py) * (rx - qx) - (qx - px) * (ry - qy)

    # Check whether two line segments intersect
    d1 = cross_product(x3, y3, x4, y4, x1, y1)
    d2 = cross_product(x3, y3, x4, y4, x2, y2)
    d3 = cross_product(x1, y1, x2, y2, x3, y3)
    d4 = cross_product(x1, y1, x2, y2, x4, y4)

    # True if (p1, p2) straddles (p3, p4) and vice versa
    if ((d1 > 0 and d2 < 0) or (d1 < 0 and d2 > 0)) and ((d3 > 0 and d4 < 0) or (d3 < 0 and d4 > 0)):
        return True

    # Verify overlap when the segments are collinear
    if d1 == 0 and min(x3, x4) <= x1 <= max(x3, x4) and min(y3, y4) <= y1 <= max(y3, y4):
        return True
    if d2 == 0 and min(x3, x4) <= x2 <= max(x3, x4) and min(y3, y4) <= y2 <= max(y3, y4):
        return True
    if d3 == 0 and min(x1, x2) <= x3 <= max(x1, x2) and min(y1, y2) <= y3 <= max(y1, y2):
        return True
    if d4 == 0 and min(x1, x2) <= x4 <= max(x1, x2) and min(y1, y2) <= y4 <= max(y1, y2):
        return True

    return False

