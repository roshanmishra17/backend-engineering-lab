from payment import process_payment


def confirm_booking(amount):

    payment_success = process_payment(amount)

    if not payment_success:
        raise ValueError("Payment failed")

    return "Booking confirmed"