from login import login


def test_ana():
    assert login(" ana@example.com ", "blue-horse")


def test_leo():
    assert login("leo@example.com", "red-boat")


def test_wrong_password():
    assert not login("ana@example.com", "nope")
