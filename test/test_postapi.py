import time

from playwright.sync_api import Playwright

def test_get_users(playwright: Playwright):
    request = playwright.request.new_context()
    url = "https://gorest.co.in/public/v3/users"
    unique_email = f"xyz_{int(time.time())}@example.com"
    print(unique_email)
    payload = {"name": "xyz", "email": unique_email, "status": "active"}
    headers = {
        "Authorization": "Bearer gorest_tmNs91OkxqZVxp8zICpOnriE01Qt8qSN9bk3o6dluWj2XMJdm",
        "Accept": "application/json, text/plain, */*",
        "Content-Type": "application/json",
    }

    response = request.post(url,headers=headers,data=payload)
    print(response.status_text)
    assert response.status == 201
    assert response.ok
    assert "application/json" in response.headers["content-type"]
    user = response.json()
    print(user)
    assert user["name"] == payload["name"]
