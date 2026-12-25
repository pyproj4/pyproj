.. _coordinate_system:

Coordinate Systems
==================

CoordinateSystem
------------------------

A coordinate system's WKT describes the axes of a CRS, but it is a fragment
of the complete CRS WKT. Use PROJJSON when saving and restoring a standalone
coordinate system:

.. code-block:: python

    from pyproj import CRS
    from pyproj.crs import CoordinateSystem

    coordinate_system = CRS.from_epsg(4326).coordinate_system
    restored = CoordinateSystem.from_json(coordinate_system.to_json())

.. autoclass:: pyproj.crs.CoordinateSystem
    :members:
    :inherited-members:


Axis
------------------------

.. autoclass:: pyproj._crs.Axis
    :members:
    :inherited-members:


Ellipsoidal2DCS
------------------------

.. autoclass:: pyproj.crs.coordinate_system.Ellipsoidal2DCS
    :members:
    :show-inheritance:
    :special-members: __new__


Ellipsoidal3DCS
------------------------

.. autoclass:: pyproj.crs.coordinate_system.Ellipsoidal3DCS
    :members:
    :show-inheritance:
    :special-members: __new__



Cartesian2DCS
------------------------

.. autoclass:: pyproj.crs.coordinate_system.Cartesian2DCS
    :members:
    :show-inheritance:
    :special-members: __new__


VerticalCS
------------------------

.. autoclass:: pyproj.crs.coordinate_system.VerticalCS
    :members:
    :show-inheritance:
    :special-members: __new__
