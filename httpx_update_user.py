import httpx

from utils.fakers import get_random_email


create_user_payload = {
  "email": f"{get_random_email()}",
  "password": "string",
  "lastName": "string",
  "firstName": "string",
  "middleName": "string"
}

login_payload = {
    "email": create_user_payload['email'],
    "password": create_user_payload['password'],
}

update_user_payload = {
    "email": f"{get_random_email()}",
    "lastName": "string",
    "firstName": "string",
    "middleName": "string"
}

create_user_response = httpx.post(
    "http://127.0.0.1:8000/api/v1/users", json=create_user_payload
)
print(create_user_response.status_code)
print(create_user_response.json())

login_response = httpx.post(
    "http://127.0.0.1:8000/api/v1/authentication/login", json=login_payload
)
print(login_response.status_code)
print(login_response.json())

update_user_headers = {
    "Authorization": f"Bearer {login_response.json()['token']['accessToken']}"
}

update_user_response = httpx.patch(
    f"http://127.0.0.1:8000/api/v1/users/{create_user_response.json()['user']['id']}", headers=update_user_headers, json=update_user_payload)

print(update_user_response.status_code)
print(update_user_response.json())
