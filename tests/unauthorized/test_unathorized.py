import pytest
import os
import allure

from dotenv import load_dotenv
from utils.auth_helper import authenticate

load_dotenv()


@allure.parent_suite("Реєстрація і Авторизація в системі")
@allure.suite("Реєстрація через логін-пароль")
@pytest.mark.prod
def test_registration(config, human_api):
    payload = {
        "first_name": "Test",
        "last_name": "Test",
        "email": os.getenv('HUM_NEW_USER'),
        "password": os.getenv('HUM_NEW_USER_PASS'),
    }
    response = human_api.post(
        path=config.endpoint.registration,
        json=payload
    )
    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Реєстрація і Авторизація в системі")
@allure.suite("Верифікація імейла")
@pytest.mark.prod
def test_email_verification(config, human_api):
    auth_key = config.db.get_auth_key_by_email(os.getenv('HUM_NEW_USER'))

    payload = {"token": auth_key}

    response = human_api.post(
        path=config.endpoint.email_verification,
        json=payload
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Реєстрація і Авторизація в системі")
@allure.suite("Відновлення паролю")
@pytest.mark.prod
def test_password_recovery(config, human_api):
    payload = {"email": f"{os.getenv('HUM_NEW_USER')}"}
    response = human_api.post(
        path=config.endpoint.password_recovery,
        json=payload
    )
    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Реєстрація і Авторизація в системі")
@allure.suite("Відновлення паролю")
@pytest.mark.prod
def test_unsuccessful_password_recovery(config, human_api):
    payload = {"email": f"{os.getenv('HUM_NEW_USER')}123"}
    response = human_api.post(
        path=config.endpoint.password_recovery,
        json=payload
    )
    assert response.status_code == 422, f"Status code is {response.status_code}"


@allure.parent_suite("Реєстрація і Авторизація в системі")
@allure.suite("Видалення акаунту")
@pytest.mark.prod
def test_delete_user_request(config, human_api):
    response, token, elapsed_time = authenticate(os.getenv('HUM_NEW_USER'), os.getenv('HUM_NEW_USER_PASS'))
    user_id = config.db.get_user_id_by_email(os.getenv('HUM_NEW_USER'))

    response = human_api.delete(
        path=f"{config.endpoint.delete_account}{user_id}",
        cookies={"authToken": token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Реєстрація і Авторизація в системі")
@allure.suite("Видалення акаунту")
@pytest.mark.prod
def test_delete_user_by_token(config, human_api):
    response, token, elapsed_time = authenticate(os.getenv('HUM_NEW_USER'), os.getenv('HUM_NEW_USER_PASS'))
    delete_token = config.db.get_delete_account_token_by_email(os.getenv('HUM_NEW_USER'))

    payload = {"token": delete_token}

    response = human_api.delete(
        path=config.endpoint.delete_account_by_token,
        json=payload,
        cookies={"authToken": token}
    )

    assert response.status_code == 204, f"Status code is {response.status_code}"
