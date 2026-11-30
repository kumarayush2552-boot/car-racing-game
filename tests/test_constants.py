from car_racing.constants import (
    CAR_HEIGHT,
    CAR_WIDTH,
    ROAD_WIDTH,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)


def test_window_dimensions_are_positive():
    assert SCREEN_WIDTH > 0
    assert SCREEN_HEIGHT > 0


def test_vehicle_fits_inside_window():
    assert CAR_WIDTH < SCREEN_WIDTH
    assert CAR_HEIGHT < SCREEN_HEIGHT


def test_road_is_narrower_than_window():
    assert ROAD_WIDTH < SCREEN_WIDTH
