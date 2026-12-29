from unittest.mock import MagicMock, Mock

import pytest
from booking import SeatLockedError, lock_seat


def test_successful_lock():

    # Arrange
    redis_client = Mock()
    redis_client.set.return_value = True

    # Act
    result = lock_seat(redis_client, 101, 1)

    # Assert
    assert result is True

    redis_client.set.assert_called_once_with(
        "seat:101",
        1,
        nx=True,
        ex=300
    )

def test_seat_already_locked():

    # Arrange
    redis_client = Mock()
    redis_client.set.return_value = False

    # Act and Assert
    with pytest.raises(
        SeatLockedError,
        match="Seat is already locked"
    ):
        lock_seat(redis_client, 101, 1)

def test_consecutive_lock_attempts():

    redis_client = Mock()
    redis_client.set.side_effect = [True, None]

    result = lock_seat(redis_client, 101, 1)

    assert result is True

    with pytest.raises(SeatLockedError):
        lock_seat(redis_client, 101, 2)

def test_redis_connection_failure():

    redis_client = Mock()

    redis_client.set.side_effect = ConnectionError(
        "Redis is unavailable"
    )

    with pytest.raises(
        ConnectionError,
        match="Redis is unavailable"
    ):
        lock_seat(redis_client, 101, 1)

def has_bookings(bookings):

    if len(bookings) > 0:
        return True

    return False

def test_has_bookings():

    bookings = MagicMock()
    bookings.__len__.return_value = 3

    result = has_bookings(bookings)

    assert result is True

def test_has_no_bookings():

    bookings = MagicMock()
    bookings.__len__.return_value = 0

    result = has_bookings(bookings)

    assert result is False