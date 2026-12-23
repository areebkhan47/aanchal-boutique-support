from safety import check_safety


def test_safe_message():
    assert check_safety(
        "Thank you for contacting Aanchal Boutique."
    ) is True


def test_prohibited_word():
    assert check_safety("You are an idiot") is False


def test_case_insensitive_word():
    assert check_safety("You are an IDIOT") is False


def test_email_detection():
    assert check_safety(
        "Contact us at customer@example.com"
    ) is False


def test_phone_detection():
    assert check_safety(
        "Call us at 1234567890"
    ) is False


def test_empty_message():
    assert check_safety("") is False


def test_whitespace_message():
    assert check_safety("   ") is False


def test_non_string_input():
    assert check_safety(None) is False