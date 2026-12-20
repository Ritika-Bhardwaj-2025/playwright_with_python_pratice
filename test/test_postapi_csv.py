import csv

from playwright.sync_api import Playwright

def read_users_from_csv(file_path):
    with open(file_path, mode="r", encoding='utf-8') as file:
        return list(csv.DictReader(file))

def test_get_users(playwright: Playwright):
    request = playwright.request.new_context()
    url = "https://gorest.co.in/public/v3/users"
    users = read_users_from_csv("users.csv")

    for user_data in users:
        payload = {"name": user_data["name"], "email": user_data["email"], "status": user_data["status"]}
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
