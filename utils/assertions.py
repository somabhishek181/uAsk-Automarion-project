def assert_response_is_valid(response_text):
    assert response_text is not None
    assert len(response_text.strip()) > 10


def assert_no_html_break(response_text):
    assert "<script>" not in response_text
    assert "</script>" not in response_text


def assert_not_hallucinated(response_text, keywords):
    response_lower = response_text.lower()
    for keyword in keywords:
        assert keyword.lower() in response_lower
