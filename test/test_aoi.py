import pytest

from pyproj.aoi import AreaOfInterest, BBox


def test_backwards_compatible_import_paths():
    from pyproj.transformer import (  # noqa: F401 pylint: disable=unused-import
        AreaOfInterest,
    )


def test_contains():
    assert BBox(1, 1, 4, 4).contains(BBox(2, 2, 3, 3))


def test_not_contains():
    assert not BBox(1, 1, 4, 4).contains(BBox(2, 2, 5, 5))


def test_intersects():
    assert BBox(1, 1, 4, 4).intersects(BBox(2, 2, 5, 5))


def test_not_intersects():
    assert not BBox(1, 1, 4, 4).intersects(BBox(10, 10, 20, 20))


@pytest.mark.parametrize("inside", [BBox(150, 0, 160, 10), BBox(-170, 0, -160, 10)])
def test_antimeridian(inside):
    crossing = BBox(98.69, -60, -68, 66.67)
    assert crossing.intersects(inside)
    assert inside.intersects(crossing)
    assert crossing.contains(inside)
    assert not inside.contains(crossing)
    assert not crossing.intersects(BBox(-60, 0, 90, 10))
    assert BBox(170, 0, -170, 10).intersects(BBox(175, 5, -175, 15))
    assert crossing.contains(BBox(170, 0, -170, 10))
    assert BBox(-180, -90, 180, 90).contains(crossing)


@pytest.mark.parametrize("aoi_class", [AreaOfInterest, BBox])
@pytest.mark.parametrize(
    "input",
    [
        (None, None, None, None),
        (float("nan"), float("nan"), float("nan"), float("nan")),
        (None, 0, 0, 0),
        (float("nan"), 0, 0, 0),
        (0, None, 0, 0),
        (0, float("nan"), 0, 0),
        (0, 0, None, 0),
        (0, 0, float("nan"), 0),
        (0, 0, 0, None),
        (0, 0, 0, float("nan")),
    ],
)
def test_null_input(aoi_class, input):
    with pytest.raises(ValueError, match=r"NaN or None values are not allowed."):
        aoi_class(*input)
