from validator import validate_email, validate_password, validate_username


def test_email_valid():
    assert validate_email("foo@bar.com")


def test_email_invalid():
    assert not validate_email("not-an-email")
    assert not validate_email("a@b")


def test_username_ok():
    assert validate_username("alice_42")


def test_username_too_short():
    assert not validate_username("ab")


def test_password_ok():
    assert validate_password("Hunter2Strong")


def test_password_no_upper():
    assert not validate_password("hunter2hunter")
