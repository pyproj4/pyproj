.. _crs:

CRS
===

CRS
----

Use :attr:`pyproj.crs.CRS.celestial_body_name` to identify the celestial body
associated with a CRS.

.. code-block:: pycon

    >>> from pyproj import CRS
    >>> CRS.from_epsg(4326).celestial_body_name
    'Earth'
    >>> CRS.from_authority("IAU_2015", 49900).celestial_body_name
    'Mars'

.. autoclass:: pyproj.crs.CRS
    :members:
    :inherited-members:
    :special-members: __init__


GeographicCRS
------------------------

.. autoclass:: pyproj.crs.GeographicCRS
    :members:
    :show-inheritance:
    :special-members: __init__


DerivedGeographicCRS
------------------------

.. autoclass:: pyproj.crs.DerivedGeographicCRS
    :members:
    :show-inheritance:
    :special-members: __init__


GeocentricCRS
------------------------

.. autoclass:: pyproj.crs.GeocentricCRS
    :members:
    :show-inheritance:
    :special-members: __init__


ProjectedCRS
-----------------------

.. autoclass:: pyproj.crs.ProjectedCRS
    :members:
    :show-inheritance:
    :special-members: __init__


VerticalCRS
-----------------------

.. autoclass:: pyproj.crs.VerticalCRS
    :members:
    :show-inheritance:
    :special-members: __init__


BoundCRS
-----------------------

.. autoclass:: pyproj.crs.BoundCRS
    :members:
    :show-inheritance:
    :special-members: __init__

CompoundCRS
-----------------------

.. autoclass:: pyproj.crs.CompoundCRS
    :members:
    :show-inheritance:
    :special-members: __init__


CustomConstructorCRS
------------------------

.. autoclass:: pyproj.crs.CustomConstructorCRS
    :members:
    :show-inheritance:
    :special-members: __init__


is_wkt
-----------------

.. autofunction:: pyproj.crs.is_wkt


is_proj
------------------

.. autofunction:: pyproj.crs.is_proj
