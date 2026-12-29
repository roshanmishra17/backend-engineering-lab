def process_payment(amount):
    return True


def book_flight(amount):

    payment_success = process_payment(amount)

    if not payment_success:
        raise ValueError("Payment failed")

    return "Booking confirmed"