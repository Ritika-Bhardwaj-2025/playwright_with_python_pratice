from playwright.sync_api import Page
import json

def test_mock_user(page: Page):
    mock_data = {
        "name" : "Testing Funda",
        "email" : "testing@example.com",
        "status" : "inactive"
    }

    page.route("**/public/v3/users", lambda route: route.fulfill(
        status=201,
        content_type='application/json',
        data=json.dumps(mock_data)
    ))

    with page.expect_response("**/public/v3/users") as response_info:
        page.evaluate("""
            fetch("https://gorest.co.in/public/v3/users", {method: "POST"})
        """)

    body = response_info.value.json()
    assert response_info.value.status == 201
    assert body["name"] == mock_data["name"]