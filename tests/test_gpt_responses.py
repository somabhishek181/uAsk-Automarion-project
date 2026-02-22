import json

def test_public_service_response(driver, chat_page):
    with open("data/test-data.json", encoding="utf-8") as f:
        data = json.load(f)

    prompt = data["english"]["emirates_id"]["prompt"]
    expected_keywords = data["english"]["emirates_id"]["expected_keywords"]

    chat_page.enter_message(prompt)
    chat_page.send_message()

    response = chat_page.get_latest_response().lower()

    for word in expected_keywords:
        assert word in response
