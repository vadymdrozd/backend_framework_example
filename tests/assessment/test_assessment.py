import os
import pytest
import allure


@allure.parent_suite("Оцінювання і відвідуваність")
@allure.suite("Виставлення поточних оцінок")
@pytest.mark.assessments
def test_post_assessment(config, teacher_token, human_api):
    payload = {
        "learner_id": os.getenv('HUM_PUPIL_ID'),
        "type_id": 2,
        "lesson_task_id": os.getenv('HUM_LESSON_TASK_ID'),
        "entity_type": 2,
        "entity_id": os.getenv('HUM_LESSON_TASK_ID'),
        "int_value": 9,
        "grade": 3,
        "type": 0
    }

    response = human_api.post(
        path=config.endpoint.teacher.mark_assessment,
        cookies={"authToken": teacher_token},
        json=payload
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Оцінювання і відвідуваність")
@allure.suite("Виставлення тематичних оцінок")
@pytest.mark.assessments
def test_post_thematic_assessment(config, teacher_token, human_api):
    payload = {
        "entity_id": os.getenv('HUM_THEMATIC_ENTITY_ID'),
        "entity_type": 6,
        "grade": 3,
        "int_value": 10,
        "learner_id": os.getenv('HUM_PUPIL_ID'),
        "theme_container_id": os.getenv('HUM_THEMATIC_ENTITY_ID'),
        "type": 0,
        "type_id": 8
    }

    response = human_api.post(
        path=config.endpoint.teacher.mark_assessment,
        cookies={"authToken": teacher_token},
        json=payload
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Оцінювання і відвідуваність")
@allure.suite("Виставлення семестрових оцінок")
@pytest.mark.assessments
def test_post_semester_1_assessment(config, teacher_token, human_api):
    payload = {
        "entity_id": os.getenv('HUM_SEMESTER_1_ENTITY_ID'),
        "entity_type": 3,
        "grade": 3,
        "int_value": 10,
        "learner_id": os.getenv('HUM_PUPIL_ID'),
        "type": 0,
        "type_id": 8
    }

    response = human_api.post(
        path=config.endpoint.teacher.mark_assessment,
        cookies={"authToken": teacher_token},
        json=payload
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Оцінювання і відвідуваність")
@allure.suite("Виставлення семестрових оцінок")
@pytest.mark.assessments
def test_post_semester_2_assessment(config, teacher_token, human_api):
    payload = {
        "entity_id": os.getenv('HUM_SEMESTER_2_ENTITY_ID'),
        "entity_type": 4,
        "grade": 3,
        "int_value": 10,
        "learner_id": os.getenv('HUM_PUPIL_ID'),
        "type": 0,
        "type_id": 10
    }

    response = human_api.post(
        path=config.endpoint.teacher.mark_assessment,
        cookies={"authToken": teacher_token},
        json=payload
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Оцінювання і відвідуваність")
@allure.suite("Видалення семестрових оцінок")
@pytest.mark.assessments
def test_delete_semester_2_assessment(config, teacher_token, human_api):
    payload = {
        "entity_id": os.getenv('HUM_SEMESTER_2_ENTITY_ID'),
        "entity_type": 4,
        "int_value": None,
        "learner_id": os.getenv('HUM_PUPIL_ID'),
        "type_id": 10
    }
    response = human_api.post(
        path=config.endpoint.teacher.mark_assessment,
        cookies={"authToken": teacher_token},
        json=payload
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Оцінювання і відвідуваність")
@allure.suite("Видалення семестрових оцінок")
@pytest.mark.assessments
def test_delete_semester_1_assessment(config, teacher_token, human_api):
    payload = {
        "entity_id": os.getenv('HUM_SEMESTER_1_ENTITY_ID'),
        "entity_type": 3,
        "int_value": None,
        "learner_id": os.getenv('HUM_PUPIL_ID'),
        "type_id": 8
    }
    response = human_api.post(
        path=config.endpoint.teacher.mark_assessment,
        cookies={"authToken": teacher_token},
        json=payload
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Оцінювання і відвідуваність")
@allure.suite("Видалення тематичних оцінок")
@pytest.mark.assessments
def test_delete_thematic_assessment(config, teacher_token, human_api):
    payload = {
        "learner_id": os.getenv('HUM_PUPIL_ID'),
        "type_id": 8,
        "theme_container_id": os.getenv('HUM_THEMATIC_ENTITY_ID'),
        "entity_type": 6,
        "entity_id": os.getenv('HUM_THEMATIC_ENTITY_ID'),
        "int_value": None,
        "approvalAssessment": {
            "reasonCreateText": ""
        }
    }
    response = human_api.post(
        path=config.endpoint.teacher.mark_assessment,
        cookies={"authToken": teacher_token},
        json=payload
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Оцінювання і відвідуваність")
@allure.suite("Видалення оцінок")
@pytest.mark.assessments
def test_delete_assessment(config, teacher_token, human_api):
    payload = {
        "learner_id": os.getenv('HUM_PUPIL_ID'),
        "type_id": 2,
        "lesson_task_id": os.getenv('HUM_LESSON_TASK_ID'),
        "entity_type": 2,
        "entity_id": os.getenv('HUM_LESSON_TASK_ID'),
        "int_value": None,
        "approvalAssessment": {
            "reasonCreateText": ""
        }

    }
    response = human_api.post(
        path=config.endpoint.teacher.mark_assessment,
        cookies={"authToken": teacher_token},
        json=payload
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"
