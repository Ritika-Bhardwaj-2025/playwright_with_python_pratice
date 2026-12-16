from playwright.sync_api import Playwright

def test_get_users(playwright: Playwright):
    request = playwright.request.new_context()
    url = "https://gorest.co.in/public/v3/users?page[size]=10"

    response = request.get(
        url,
        headers={"Accept": "application/json, text/plain, */*"}
    )

    assert response.status == 200
    assert response.ok
    assert "application/json" in response.headers["content-type"]
    users = response.json()["data"]

    assert len(users) > 0
    print("Users: ", users)
    first_user = users[0]
    print("First User: ", first_user)

    assert isinstance(first_user["read_only"], bool)  ## verification of schema data type
    assert first_user["status"] in ["active", "inactive"]