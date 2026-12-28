import pytest
from booking import book_seats, SeatUnavailableError


def test_booking():
    with pytest.raises(ValueError):
        book_seats(10, 3)

