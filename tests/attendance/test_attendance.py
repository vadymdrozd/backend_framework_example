import json
import os
import allure


@allure.parent_suite("Оцінювання і відвідуваність")
@allure.suite("Виставлення відсутності")
def test_post_attendance(config, teacher_token, human_api):
    payload = {
        "status": 0,
        "theme_id": os.getenv('HUM_THEME_ID'),
        "student_id": os.getenv('HUM_PUPIL_ID')
    }

    response = human_api.post(
        path=config.endpoint.teacher.post_attendance,
        cookies={"authToken": teacher_token},
        json=payload
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"

    response_json = json.loads(response.text)
    os.environ['ATTENDANCE_ID'] = f"{response_json['id']}"


@allure.parent_suite("Оцінювання і відвідуваність")
@allure.suite("Редагування відсутності")
def test_modify_attendance(config, teacher_token, human_api):
    payload = {
        "status": 2
    }

    response = human_api.patch(
        path=config.endpoint.teacher.modify_attendance + os.getenv('ATTENDANCE_ID'),
        cookies={"authToken": teacher_token},
        json=payload,
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Оцінювання і відвідуваність")
@allure.suite("Видалення відсутності")
def test_delete_attendance(config, teacher_token, human_api):
    response = human_api.delete(
        path=config.endpoint.teacher.modify_attendance + os.getenv('ATTENDANCE_ID'),
        cookies={"authToken": teacher_token},

    )
    assert response.status_code == 204, f"Status code is {response.status_code}"
