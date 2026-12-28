
class SeatUnavailableError(Exception):
    pass


def book_seats(available_seats, requested_seats):

    if requested_seats <= 0:
        raise ValueError("Invalid seat quantity")

    if requested_seats > available_seats:
        raise SeatUnavailableError(
            "Not enough seats available"
        )

    return available_seats - requested_seats