import pytest
from loyalty import loyalty_points


def test_guest_below_twenty_gets_zero_points():
    # Arrange
    amount = 19
    is_member = False
    # Act
    result = loyalty_points(amount, is_member)
    # Assert
    assert result == 0


def test_guest_exact_twenty_boundary_gets_one_point():
    # Arrange
    amount = 20
    is_member = False
    # Act
    result = loyalty_points(amount, is_member)
    # Assert
    assert result == 1


def test_member_forty_gets_doubled_points():
    # Arrange
    amount = 40
    is_member = True
    # Act
    result = loyalty_points(amount, is_member)
    # Assert
    assert result == 4


def test_zero_amount_gets_zero_points():
    # Arrange / Act
    result = loyalty_points(0, True)
    # Assert
    assert result == 0


def test_negative_amount_raises_value_error():
    # Arrange
    amount = -50
    # Act / Assert
    with pytest.raises(ValueError, match="від'ємною"):
        loyalty_points(amount, False)
