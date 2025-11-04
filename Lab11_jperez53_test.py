import pytest
from Lab11_jperez53 import rotation_degrees

def test_rotation_degrees_positive_under_360() -> None:
    # positive unit tests when 0 <= arg <= 360
    assert rotation_degrees(100) == 100
    assert rotation_degrees(260) == 260

def test_rotation_degrees_over_360() -> None:
    # positive unit tests when arg > 360
    assert rotation_degrees(460) == 100
    assert rotation_degrees(820) == 100
    assert rotation_degrees(720) == 360

def test_rotation_degrees_negative() -> None:
    # positive unit tests when arg < 0
    assert rotation_degrees(-100) == 260
    assert rotation_degrees(-460) == 260
    assert rotation_degrees(-820) == 260
    assert rotation_degrees(-360) == 0
    assert rotation_degrees(-720) == 0
    assert rotation_degrees(-260) == 100

def test_rotation_degrees_using_strings() -> None:
    # negative unit tests when arg is a string instead of int
    assert rotation_degrees('100') == None
    assert rotation_degrees('hello') == None

def test_rotation_degrees_using_floats() -> None:
    # negative unit tests when arg is a float instead of int
    assert rotation_degrees(100.10) == None
    assert rotation_degrees(-460.46) == None
    assert rotation_degrees(100.0) == None

def test_rotation_degrees_boundaries() -> None:
    # boundary unit tests when arg is 0 or 360, which are at the boundaries of conditionals in the function
    assert rotation_degrees(0) == 0
    assert rotation_degrees(360) == 360

def test_rotation_degrees_extreme_inputs() -> None:
    # edge unit tests to ensure extreme args still work
    assert rotation_degrees(360000) == 360
    assert rotation_degrees(-360000) == 0