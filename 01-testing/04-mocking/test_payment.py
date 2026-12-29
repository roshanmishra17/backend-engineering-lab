import pytest
from unittest.mock import patch
from payment import book_flight


def test_successful_payment():

    with patch("payment.process_payment") as mock_payment:

        # Arrange
        mock_payment.return_value = True

        # Act
        result = book_flight(5000)

        # Assert
        assert result == "Booking confirmed"

        mock_payment.assert_called_once_with(5000)

def test_unsuccessful_payment():

    with patch("payment.process_payment") as mock_payment:

        # Arrange
        mock_payment.return_value = False

        # Act
        with pytest.raises(ValueError, match="Payment failed"):
            book_flight(5000)

        mock_payment.assert_called_once_with(5000)

def test_payment_timeout():

    with patch("payment.process_payment") as mock_payment:

        mock_payment.side_effect = TimeoutError(
            "Payment gateway timeout"
        )

        with pytest.raises(
            TimeoutError,
            match="Payment gateway timeout"
        ):
            book_flight(5000)

        mock_payment.assert_called_once_with(5000)