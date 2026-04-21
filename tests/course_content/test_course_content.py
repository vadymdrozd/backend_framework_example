import pytest
import allure
import os
import json


@allure.parent_suite("Зміст курсу")
@allure.suite("Перегляд змісту курсу")
@pytest.mark.course_content
def test_get_lesson_plan(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.lesson_plan,
        cookies={"authToken": teacher_token}
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Зміст курсу")
@allure.suite("Створення теми")
@pytest.mark.course_content
def test_create_theme_container(config, teacher_token, human_api):
    payload = {
        "lesson_plan_id": os.getenv('HUM_LESSON_PLAN_ID'),
        "title": "Тема 2",
        "position": 2
    }

    response = human_api.post(
        path=config.endpoint.teacher.theme_container,
        cookies={"authToken": teacher_token},
        json=payload
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"

    response_dict = json.loads(response.content)
    os.environ['HUM_THEME_CONTAINER_ID'] = str(response_dict["id"])


@allure.parent_suite("Зміст курсу")
@allure.suite("Створення уроку")
@pytest.mark.course_content
def test_create_theme(config, teacher_token, human_api):
    payload = {
        "theme_container_id": os.getenv('HUM_THEME_CONTAINER_ID'),
        "title": "Урок 1"
    }

    response = human_api.post(
        path=config.endpoint.teacher.theme,
        cookies={"authToken": teacher_token},
        json=payload
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"

    response_dict = json.loads(response.content)
    os.environ['HUM_NEW_THEME_ID'] = str(response_dict["id"])


@allure.parent_suite("Зміст курсу")
@allure.suite("Створення діяльності")
@pytest.mark.course_content
def test_create_lesson_task_activity(config, teacher_token, human_api):
    response = human_api.get(
        path=f"{config.endpoint.teacher.create_lesson_task_draft}{os.getenv('HUM_NEW_THEME_ID')}",
        cookies={"authToken": teacher_token}
    )
    lesson_task_draft_dict = json.loads(response.text)

    os.environ['HUM_LESSON_TASK_ID_2'] = str(lesson_task_draft_dict['id'])

    payload = {
        "published": 1,
        "type_id": 1
    }

    response = human_api.patch(
        path=f"{config.endpoint.teacher.lesson_task}{os.getenv('HUM_LESSON_TASK_ID_2')}",
        json=payload,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Creating error. Status code is {response.status_code}"


@allure.parent_suite("Зміст курсу")
@allure.suite("Публікація діяльності")
@pytest.mark.course_content
def test_publish_lesson_task(config, teacher_token, human_api):
    response = human_api.post(
        path=config.endpoint.teacher.lesson_task_publish,
        cookies={"authToken": teacher_token},
        json={"id": os.getenv('HUM_LESSON_TASK_ID_2')}
    )

    assert response.status_code == 200, f"Publishing error. Status code is {response.status_code}"


@allure.parent_suite("Зміст курсу")
@allure.suite("Перегляд матеріалів уроку Вчитель")
@pytest.mark.course_content
def test_get_theme_materials_by_teacher(config, teacher_token, human_api):
    response = human_api.get(
        path=f"{config.endpoint.teacher.theme}/{os.getenv('HUM_NEW_THEME_ID')}?expand=members,home_tasks.assessments,"
             f"home_tasks.recipients,home_tasks.type,home_tasks.home_tasks_users,home_tasks.files,"
             f"home_tasks.links.attachment,home_tasks.content,lesson_tasks.type,lesson_tasks.assessments,"
             f"lesson_tasks.content,home_tasks.assessments.assessmentApprove.senderUser,"
             f"home_tasks.assessments.assessmentApprove.executorUser,"
             f"lesson_tasks.assessments.assessmentApprove.senderUser,"
             f"lesson_tasks.assessments.assessmentApprove.executorUser,students",
        cookies={"authToken": teacher_token}
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Зміст курсу")
@allure.suite("Перегляд матеріалів уроку Учень")
@pytest.mark.course_content
def test_get_theme_materials_by_pupil(config, pupil_token, human_api):
    response = human_api.get(
        path=f"{config.endpoint.pupil.theme}/{os.getenv('HUM_NEW_THEME_ID')}?expand=members,home_tasks.assessments,"
             f"home_tasks.recipients,home_tasks.type,home_tasks.home_tasks_users,home_tasks.files,"
             f"home_tasks.links.attachment,home_tasks.content,lesson_tasks.type,lesson_tasks.assessments,"
             f"lesson_tasks.content",
        cookies={"authToken": pupil_token}
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Зміст курсу")
@allure.suite("Скасування публікації діяльності")
@pytest.mark.course_content
def test_unpublish_lesson_task(config, teacher_token, human_api):
    response = human_api.post(
        path=config.endpoint.teacher.lesson_task_unpublish,
        cookies={"authToken": teacher_token},
        json={"id": os.getenv('HUM_LESSON_TASK_ID_2')}
    )

    assert response.status_code == 200, f"Unpublishing error. Status code is {response.status_code}"


@allure.parent_suite("Зміст курсу")
@allure.suite("Видалення діяльності")
@pytest.mark.course_content
def test_delete_lesson_task(config, teacher_token, human_api):
    response = human_api.delete(
        path=f"{config.endpoint.teacher.lesson_task}{os.getenv('HUM_LESSON_TASK_ID_2')}",
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 204, f"Deleting error. Status code is {response.status_code}"


@allure.parent_suite("Зміст курсу")
@allure.suite("Видалення уроку")
@pytest.mark.course_content
def test_delete_theme(config, teacher_token, human_api):
    response = human_api.delete(
        path=f"{config.endpoint.teacher.theme}/{os.getenv('HUM_NEW_THEME_ID')}",
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 204, f"Deleting error. Status code is {response.status_code}"


@allure.parent_suite("Зміст курсу")
@allure.suite("Видалення теми")
@pytest.mark.course_content
def test_delete_theme(config, teacher_token, human_api):
    response = human_api.delete(
        path=f"{config.endpoint.teacher.theme_container}/{os.getenv('HUM_THEME_CONTAINER_ID')}",
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 204, f"Deleting error. Status code is {response.status_code}"
