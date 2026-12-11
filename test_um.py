from um import count


def test_basic_matches():
    assert count("um") == 1
    assert count("hello, um, world") == 1
    assert count("um?") == 1
    assert count("Um, thanks for the album.") == 1
    assert count("Um, thanks, um...") == 2


def test_case_insensitive():
    assert count("UM") == 1
    assert count("uM") == 1
    assert count("Um um UM uM") == 4


def test_substrings_not_counted():
    assert count("yummy") == 0
    assert count("album") == 0
    assert count("umbrella") == 0
    assert count("summer") == 0
    assert count("drum") == 0
    assert count("ummm") == 0


def test_no_matches():
    assert count("") == 0
    assert count("hello, world") == 0


def test_punctuation_boundaries():
    assert count("(um)") == 1
    assert count("um.um,um!um") == 4
    assert count("so-um-yeah") == 1


def test_multiple_in_sentence():
    assert count("I, um, well, um, you know, um, maybe") == 3
