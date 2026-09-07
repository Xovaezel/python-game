import main


def test_add_positive():
    assert main.add(1, 2) == 3


def test_add_negative():
    assert main.add(-1, -2) == -3


def test_failing():
    assert False, "planted failure to trigger the test runner"
