import pytest


@pytest.fixture(scope="function")
def numbers():
    print("\nSetup")

    data = [1, 2, 3]

    yield data

    print("\nTeardown")
    data.clear()


def test_one(numbers):
    print("Executing test one")
    numbers.append(4)
    assert len(numbers) == 4


def test_two(numbers):
    print("Executing test two")
    assert len(numbers) == 3