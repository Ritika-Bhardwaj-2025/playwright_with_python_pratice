from playwright.sync_api import Page
import json

def test_mock_user(page: Page):
    mock_data = {
        "name" : "Testing Funda",
        "email" : "testing@example.com",
        "status" : "inactive"
    }

    page.goto("https://gorest.co.in")
    page.route("**/public/v3/users", lambda route: route.fulfill(
        status=201,
        content_type="application/json",
        body=json.dumps(mock_data)
    ))

    with page.expect_response("**/public/v3/users") as response_info:
        page.evaluate("""
            async () => {
                await fetch("https://gorest.co.in/public/v3/users", {
                    method: "POST"
                });
            }
        """)

    response = response_info.value
    body = response.json()
    assert response.status == 201
    assert body["name"] == mock_data["name"]
    print("Status:", response.status)
    print("Response:", body)
