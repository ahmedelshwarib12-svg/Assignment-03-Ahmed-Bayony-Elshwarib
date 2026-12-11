from numb3rs import validate


def test_valid_addresses():
    assert validate("127.0.0.1")
    assert validate("0.0.0.0")
    assert validate("255.255.255.255")
    assert validate("1.2.3.4")
    assert validate("192.168.1.1")


def test_first_byte_out_of_range():
    assert not validate("256.0.0.0")
    assert not validate("275.3.6.28")
    assert not validate("512.512.512.512")


def test_other_bytes_out_of_range():
    assert not validate("0.256.0.0")
    assert not validate("0.0.256.0")
    assert not validate("0.0.0.256")
    assert not validate("1.2.3.1000")


def test_wrong_number_of_bytes():
    assert not validate("1.2.3")
    assert not validate("1.2.3.4.5")
    assert not validate("255.255.255.255.255")
    assert not validate("1")


def test_leading_zeros():
    assert not validate("192.168.001.1")
    assert not validate("01.2.3.4")
    assert not validate("1.2.3.04")


def test_non_numeric():
    assert not validate("cat")
    assert not validate("a.b.c.d")
    assert not validate("1.2.3.x")
    assert not validate("-1.2.3.4")


def test_bad_formatting():
    assert not validate("1..3.4")
    assert not validate(".1.2.3")
    assert not validate("1.2.3.")
    assert not validate("1,2,3,4")
