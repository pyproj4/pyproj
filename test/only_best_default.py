"""
Run in a new process by test_transformer__only_best_default__noop.
PROJ reads PROJ_ONLY_BEST_DEFAULT only once for each context.
"""

import sys
from math import inf

from pyproj import Transformer
from pyproj.datadir import set_data_dir

# only has proj.db, so there are no grids
set_data_dir(sys.argv[1])

transformer = Transformer.from_crs("EPSG:4326+5773", "EPSG:4979")
for direction in ("FORWARD", "INVERSE"):
    point = transformer.transform(34.2048, -118.1733, 0, direction=direction)
    assert point == (inf, inf, inf), point
    points = transformer.transform([34.2048], [-118.1733], [0], direction=direction)
    assert points == ([inf], [inf], [inf]), points
    points = list(
        transformer.itransform([(34.2048, -118.1733, 0)], direction=direction)
    )
    assert points == [(inf, inf, inf)], points
    bounds = transformer.transform_bounds(34, -119, 35, -118, direction=direction)
    assert bounds == (inf, inf, inf, inf), bounds
