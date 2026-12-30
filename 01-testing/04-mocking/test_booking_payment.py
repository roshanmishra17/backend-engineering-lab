import pytest
from unittest.mock import patch
from booking_payment import confirm_booking


def test_failed_booking():

    with patch("booking_payment.process_payment") as mock_payment:

        mock_payment.return_value = False

        with pytest.raises(ValueError, match="Payment failed"):
            confirm_booking(5000)

        mock_payment.assert_called_once_with(5000)