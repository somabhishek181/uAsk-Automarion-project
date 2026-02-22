def test_chat_widget_loads(driver):
    driver.get("https://beta-ask.u.ae/en/uask")
    # title might render as 'U-Ask' or 'UAsk' depending on site; accept both
    assert "U-Ask" in driver.title or "UAsk" in driver.title


def test_user_can_send_message(driver, chat_page):
    chat_page.enter_message("How can I renew my Emirates ID?")
    chat_page.send_message()

    response = chat_page.get_latest_response()
    assert len(response) > 0
    assert chat_page.is_input_cleared()
