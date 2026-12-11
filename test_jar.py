import pytest

from jar import Jar


def test_init():
    jar = Jar()
    assert jar.capacity == 12
    assert jar.size == 0

    jar = Jar(5)
    assert jar.capacity == 5
    assert jar.size == 0

    jar = Jar(0)
    assert jar.capacity == 0

    with pytest.raises(ValueError):
        Jar(-1)

    with pytest.raises(ValueError):
        Jar("12")

    with pytest.raises(ValueError):
        Jar(1.5)


def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"


def test_deposit():
    jar = Jar()
    jar.deposit(3)
    assert jar.size == 3
    jar.deposit(4)
    assert jar.size == 7

    jar.deposit(5)
    assert jar.size == 12

    with pytest.raises(ValueError):
        jar.deposit(1)
    assert jar.size == 12


def test_deposit_exceeds_capacity_in_one_call():
    jar = Jar(5)
    with pytest.raises(ValueError):
        jar.deposit(6)
    assert jar.size == 0


def test_withdraw():
    jar = Jar()
    jar.deposit(10)
    jar.withdraw(4)
    assert jar.size == 6
    jar.withdraw(6)
    assert jar.size == 0

    with pytest.raises(ValueError):
        jar.withdraw(1)
    assert jar.size == 0


def test_withdraw_more_than_available():
    jar = Jar()
    jar.deposit(2)
    with pytest.raises(ValueError):
        jar.withdraw(3)
    assert jar.size == 2


def test_capacity_is_unchanged_by_operations():
    jar = Jar(8)
    jar.deposit(5)
    jar.withdraw(2)
    assert jar.capacity == 8


def test_mixed_sequence():
    jar = Jar(10)
    jar.deposit(4)
    jar.withdraw(1)
    jar.deposit(6)
    assert jar.size == 9
    assert str(jar) == "🍪" * 9
    jar.withdraw(9)
    assert str(jar) == ""
