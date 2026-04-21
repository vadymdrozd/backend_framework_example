import requests

from time import perf_counter
from core.config.config import Config


def authenticate(email, password):
    auth_url = Config.endpoint.auth
    auth_data = {"email": email, "password": password}
    print(f"Authentication Request Data: {auth_data}")

    start_time = perf_counter()

    response = requests.post(auth_url, json=auth_data)

    elapsed_time = int(
        (perf_counter() - start_time) * 1000
    )  # Calculate elapsed time in milliseconds

    print(response.text)

    print(f"Authentication Request URL: {response.request.url}")
    print(f"Authentication Response Status Code: {response.status_code}")
    print(f"Authentication Response Content: {response.text}")

    if response.status_code == 200:
        return response, response.cookies["authToken"], elapsed_time
    else:
        raise Exception("Authentication failed")


def logout(token):
    logout_url = Config.endpoint.logout
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.post(logout_url, headers=headers, verify=False)
    print(f"Status code: {response.status_code}")
    print(f"Headers: {response.headers}")
    if response.status_code != 204:
        raise Exception(f"Logout failed: {response.text}")
