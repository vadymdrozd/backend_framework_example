import json
import os
import allure
import pytest


@allure.parent_suite("Вкладенння")
@allure.suite("Додавання файлів")
@pytest.mark.prod
def test_upload_file_old_method(config, teacher_token, human_files_api):
    files = {
        'file': (
            'example.odg',
            open('core/data/example.odg', 'rb'),
            'application/vnd.oasis.opendocument.graphics'
        )
    }
    response = human_files_api.post(
        path=config.endpoint.teacher.old_file_upload,
        files=files,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"

    file_json = json.loads(response.content)
    os.environ['FILE_HASH'] = file_json['hash']


@allure.parent_suite("Вкладенння")
@allure.suite("Отримання файлів")
@pytest.mark.prod
def test_get_file_old_method(config, teacher_token, human_files_api):
    response = human_files_api.get(
        path=f"{config.endpoint.teacher.new_file_download}{os.getenv('FILE_HASH')}",
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Вкладенння")
@allure.suite("Видалення файлів")
@pytest.mark.prod
def test_delete_file_old_method(config, teacher_token, human_files_api):
    response = human_files_api.delete(
        path=f"{config.endpoint.teacher.old_file_delete}{os.getenv('FILE_HASH')}",
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 204, f"Status code is {response.status_code}"


@allure.parent_suite("Вкладенння")
@allure.suite("Додавання файлів")
@pytest.mark.prod
def test_upload_file_new_method(config, teacher_token, human_files_api):
    files = {
        'file': (
            'example.odg',
            open('core/data/example.odg', 'rb'),
            'application/vnd.oasis.opendocument.graphics'
        )
    }
    response = human_files_api.post(
        path=config.endpoint.teacher.new_file_upload,
        files=files,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"

    file_json = json.loads(response.content)
    os.environ['FILE_HASH'] = file_json['hash']


@allure.parent_suite("Вкладенння")
@allure.suite("Отримання файлів")
@pytest.mark.prod
def test_get_file_new_method(config, teacher_token, human_files_api):
    response = human_files_api.get(
        path=f"{config.endpoint.teacher.new_file_download}{os.getenv('FILE_HASH')}",
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Вкладенння")
@allure.suite("Видалення файлів")
@pytest.mark.prod
def test_unsuccessful_delete_file_old_method(config, teacher_token, human_files_api):
    response = human_files_api.delete(
        path=f"{config.endpoint.teacher.old_file_delete}{os.getenv('FILE_HASH')}",
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 404, f"Status code is {response.status_code}"


@allure.parent_suite("Вкладенння")
@allure.suite("Видалення файлів")
@pytest.mark.prod
def test_delete_file_new_method(config, teacher_token, human_files_api):
    response = human_files_api.delete(
        path=f"{config.endpoint.teacher.new_file_delete}{os.getenv('FILE_HASH')}",
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 204, f"Status code is {response.status_code}"
