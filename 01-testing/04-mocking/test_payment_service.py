import pytest
from unittest.mock import Mock, create_autospec
from payment_service import PaymentService


def test_mock_allows_nonexistent_method():

    payment = Mock()

    payment.cancel_payment.return_value = True

    assert payment.cancel_payment(5000) is True


def test_spec_rejects_nonexistent_method():

    payment = Mock(spec=PaymentService)

    with pytest.raises(AttributeError):
        payment.cancel_payment(5000)


def test_spec_allows_extra_arguments():

    payment = Mock(spec=PaymentService)

    payment.process_payment.return_value = True

    assert payment.process_payment(5000, 6000) is True


def test_autospec_rejects_extra_arguments():

    payment = create_autospec(
        PaymentService,
        instance=True
    )

    with pytest.raises(TypeError):
        payment.process_payment(5000, 6000)


def test_autospec_accepts_valid_arguments():

    payment = create_autospec(
        PaymentService,
        instance=True
    )

    payment.process_payment.return_value = True

    assert payment.process_payment(5000) is True

    payment.process_payment.assert_called_once_with(5000)