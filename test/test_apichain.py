from playwright.sync_api import Playwright

def test_api_chain(playwright: Playwright):
    request = playwright.request.new_context()
    url = "https://gorest.co.in/public/v3/users"
    response = request.get(
        url,
        headers={"Accept": "application/json, text/plain, */*"}
    )
    assert response.status == 200
    # print(response.json())
    users = response.json()["data"]
    user_id = users[1]["id"]
    print(user_id)

    url_id = f"https://gorest.co.in/public/v3/users/{user_id}"
    response_id = request.get(
        url_id,
        headers={"Accept": "application/json, text/plain, */*"}
    )
    assert response_id.status == 200
    print(response_id.json())