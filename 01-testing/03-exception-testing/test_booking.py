import pytest
from booking import book_seats, SeatUnavailableError


# def test_booking():
#     with pytest.raises(ValueError):
#         book_seats(10, 3)

@pytest.mark.parametrize(
    "available, requested, expected",
    [
        (10, 3, 7),
        (5, 5, 0),
    ]
)
def test_successful_booking(available, requested, expected):
    assert book_seats(available, requested) == expected

@pytest.mark.parametrize(
    "available, requested",
    [
        (5, 6),
        (0, 1),
    ]
)
def test_insufficient_seats(available, requested):
    with pytest.raises(SeatUnavailableError):
        book_seats(available, requested)

@pytest.mark.parametrize(
    "requested",
    [0, -2]
)
def test_invalid_seat_quantity(requested):
    with pytest.raises(ValueError):
        book_seats(10, requested)