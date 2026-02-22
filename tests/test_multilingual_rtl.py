def test_english_is_ltr(driver, chat_page):
    driver.get("https://beta-ask.u.ae/en/uask")

    chat_page.enter_message("How can I renew my Emirates ID?")
    chat_page.send_message()

    def get_text_direction(driver):
        return driver.execute_script(
            "return window.getComputedStyle(document.documentElement).direction;"
        )

    def test_english_is_ltr(driver):
        driver.get("https://beta-ask.u.ae/en/uask")
        assert get_text_direction(driver) == "ltr"

    def test_arabic_is_rtl(driver):
        driver.get("https://beta-ask.u.ae/ar/uask")
        assert get_text_direction(driver) == "rtl"


def test_arabic_is_rtl(driver, chat_page):
    driver.get("https://beta-ask.u.ae/ar/uask")

    chat_page.enter_message("كيف أجدد بطاقة الهوية الإماراتية؟")
    chat_page.send_message()

    html_dir = driver.find_element("tag name", "html").get_attribute("dir")
    lang = driver.find_element("tag name", "html").get_attribute("lang")

    assert html_dir == "rtl" or lang == "ar"
