import pytest
import json
import allure
import os


@allure.parent_suite("Завдання")
@allure.suite("Створення завдання")
@pytest.mark.home_task
def test_create_task_without_pupils(config, teacher_token, human_api):
    response = human_api.get(
        path=f"{config.endpoint.teacher.create_home_task_draft}{os.getenv('HUM_THEME_ID')}",
        cookies={"authToken": teacher_token}
    )
    task_draft_dict = json.loads(response.text)

    os.environ['HUM_NEW_TASK_ID_1'] = str(task_draft_dict['id'])

    payload = {
        'published': 1
    }

    response = human_api.patch(
        path=f"{config.endpoint.teacher.home_task}{os.getenv('HUM_NEW_TASK_ID_1')}",
        json=payload,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Creating error. Status code is {response.status_code}"


@allure.parent_suite("Завдання")
@allure.suite("Створення завдання")
@pytest.mark.home_task
def test_create_task_with_pupils(config, teacher_token, human_api):
    response = human_api.get(
        path=f"{config.endpoint.teacher.create_home_task_draft}{os.getenv('HUM_THEME_ID')}",
        cookies={"authToken": teacher_token}
    )
    response_dict = json.loads(response.text)

    os.environ['HUM_NEW_TASK_ID_2'] = str(response_dict['id'])

    recipients = config.method.course_methods.get_course_pupils(
        course_url=config.endpoint.teacher.course,
        token=teacher_token
    )

    payload = {
        "published": 1,
        "recipients": recipients
    }

    response = human_api.patch(
        path=f"{config.endpoint.teacher.home_task}{os.getenv('HUM_NEW_TASK_ID_2')}",
        json=payload,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Creating error. Status code is {response.status_code}"

    os.environ['HUM_HOME_TASK_RECIPIENTS'] = str(recipients)


@allure.parent_suite("Завдання")
@allure.suite("Видача завдання")
@pytest.mark.home_task
def test_publish_task(config, teacher_token, human_api):
    tasks_id_array = config.method.home_task_methods.get_home_tasks_ids(
        lesson_url=f"{config.endpoint.teacher.theme}/{os.getenv('HUM_THEME_ID')}",
        token=teacher_token
    )

    recipients = json.loads(os.getenv('HUM_HOME_TASK_RECIPIENTS'))

    for task in tasks_id_array:
        response = human_api.post(
            path=config.endpoint.teacher.home_task_publish,
            cookies={"authToken": teacher_token},
            json={
                "id": task,
                "recipients": recipients
            }
        )

        assert response.status_code == 200, f"Publishing error. Status code is {response.status_code}"


@allure.parent_suite("Завдання")
@allure.suite("Перегляд завдання в уроці Вчитель")
@pytest.mark.home_task
def test_view_task_in_lesson_by_teacher(config, teacher_token, human_api):
    tasks_id_array = config.method.home_task_methods.get_home_tasks_ids(
        lesson_url=f"{config.endpoint.teacher.theme}/{os.getenv('HUM_THEME_ID')}",
        token=teacher_token
    )

    assert len(tasks_id_array) == 2, f"Incorrect tasks count - {len(tasks_id_array)}"


@allure.parent_suite("Завдання")
@allure.suite("Скасування видачі завдання")
@pytest.mark.home_task
def test_unpublish_task(config, teacher_token, human_api):
    response = human_api.post(
        path=config.endpoint.teacher.home_task_unpublish,
        cookies={"authToken": teacher_token},
        json={"id": os.getenv('HUM_NEW_TASK_ID_1')}
    )

    assert response.status_code == 200, f"Unpublishing error. Status code is {response.status_code}"


@allure.parent_suite("Завдання")
@allure.suite("Перегляд завдання в уроці Учень")
@pytest.mark.home_task
def test_view_task_in_lesson_by_pupil(config, pupil_token, human_api):
    response = human_api.get(
        path=f"{config.endpoint.pupil.theme}/{os.getenv('HUM_THEME_ID')}?expand=home_tasks.home_tasks_users",
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 200, f"Getting error. Status code is {response.status_code}"

    response_dict = json.loads(response.content)

    os.environ['HUM_NEW_HOME_TASK_USER_ID'] = str(response_dict['home_tasks'][0]['home_tasks_users'][0]['id'])

    response = human_api.get(
        path=f"{config.endpoint.pupil.home_task}{os.getenv('HUM_NEW_HOME_TASK_USER_ID')}",
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 200, f"Viewing error. Status code is {response.status_code}"


@allure.parent_suite("Завдання")
@allure.suite("Здача завдання")
@pytest.mark.home_task
def test_submit_task(config, pupil_token, teacher_token, human_api):
    response = human_api.get(
        path=f"{config.endpoint.teacher.theme}/{os.getenv('HUM_THEME_ID')}?expand=home_tasks.home_tasks_users",
        cookies={"authToken": teacher_token}
    )

    response_dict = json.loads(response.content)

    for task in response_dict["home_tasks"]:
        if task["id"] == int(os.getenv('HUM_NEW_TASK_ID_2')):
            os.environ['HUM_NEW_TASK_2_GLOBAL_ID'] = str(task["home_tasks_users"][0]["id"])

    response = human_api.patch(
        path=f"{config.endpoint.pupil.submit_home_task}{os.getenv('HUM_NEW_TASK_2_GLOBAL_ID')}",
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 200, f"Submitting error. Status code is {response.status_code}"


@allure.parent_suite("Завдання")
@allure.suite("Повернення завдання на доопрацювання")
@pytest.mark.home_task
def test_reject_task(config, teacher_token, human_api):
    response = human_api.patch(
        path=f"{config.endpoint.teacher.home_task_reject}{os.getenv('HUM_NEW_TASK_2_GLOBAL_ID')}",
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Rejecting error. Status code is {response.status_code}"


@allure.parent_suite("Завдання")
@allure.suite("Прийняття завдання")
@pytest.mark.home_task
def test_accept_task(config, teacher_token, pupil_token, human_api):
    response = human_api.patch(
        path=f"{config.endpoint.pupil.submit_home_task}{os.getenv('HUM_NEW_TASK_2_GLOBAL_ID')}",
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 200, f"Submitting error. Status code is {response.status_code}"

    response = human_api.patch(
        path=f"{config.endpoint.teacher.home_task_approve}{os.getenv('HUM_NEW_TASK_2_GLOBAL_ID')}",
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Approving error. Status code is {response.status_code}"


@allure.parent_suite("Завдання")
@allure.suite("Видалення завдання")
@pytest.mark.home_task
def test_delete_task(config, teacher_token, human_api):
    tasks_id_array = config.method.home_task_methods.get_home_tasks_ids(
        lesson_url=f"{config.endpoint.teacher.theme}/{os.getenv('HUM_THEME_ID')}",
        token=teacher_token
    )

    for task_id in tasks_id_array:
        response = human_api.delete(
            path=f"{config.endpoint.teacher.home_task}{task_id}",
            cookies={"authToken": teacher_token}
        )

        assert response.status_code == 200, f"Deleting error. Status code is {response.status_code}"
