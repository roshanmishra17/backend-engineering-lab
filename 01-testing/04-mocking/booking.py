class SeatLockedError(Exception):
    pass


def lock_seat(redis_client, seat_id, user_id):

    result = redis_client.set(
        f"seat:{seat_id}",
        user_id,
        nx=True,
        ex=300
    )

    if not result:
        raise SeatLockedError("Seat is already locked")

    return True