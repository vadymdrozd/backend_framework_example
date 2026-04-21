import os
import json
import time

import allure


@allure.parent_suite("Стрічка")
@allure.suite("Перегляд стрічки курсів")
def test_course_feed(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.course_feed,
        cookies={"authToken": teacher_token},
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Стрічка")
@allure.suite("Створення посту в курсі")
def test_create_course_post(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.course_post_draft,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Draft creation error. Status code is {response.status_code}"

    draft_dict = json.loads(response.content)
    os.environ['HUM_POST_ID'] = str(draft_dict["id"])

    payload = {
        "published": 1,
        "postsContent": {
            "text": "Autotests class post"
        },
        "background": 0,
        "is_private": 0,
        "recipients": [],
        "gallery": []
    }

    response = human_api.patch(
        path=f"{config.endpoint.teacher.feed_post}{os.getenv('HUM_POST_ID')}",
        cookies={"authToken": teacher_token},
        json=payload
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Стрічка")
@allure.suite("Видалення посту в курсі")
def test_delete_course_post(config, teacher_token, human_api):
    response = human_api.delete(
        path=f"{config.endpoint.teacher.feed_post}{os.getenv('HUM_POST_ID')}",
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 204, f"Status code is {response.status_code}"


@allure.parent_suite("Стрічка")
@allure.suite("Створення опитування в курсі")
def test_create_course_poll(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.course_poll_draft,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Draft creation error. Status code is {response.status_code}"

    draft_dict = json.loads(response.content)
    os.environ['HUM_POLL_ID'] = str(draft_dict["id"])

    payload = {
        "published": 1,
        "type": 3,
        "poll": {
            "question": "Autotests question",
            "expired_at": f"{int(time.time()) + 80000}",
            "answers": [
                {
                    "text": "Autotests answer 1",
                    "img": ""
                },
                {
                    "text": "Autotests answer 2",
                    "img": ""
                }
            ]
        }
    }

    response = human_api.patch(
        path=f"{config.endpoint.teacher.feed_post}{os.getenv('HUM_POLL_ID')}",
        cookies={"authToken": teacher_token},
        json=payload
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Стрічка")
@allure.suite("Видалення опитування в курсі")
def test_delete_course_poll(config, teacher_token, human_api):
    response = human_api.delete(
        path=f"{config.endpoint.teacher.feed_post}{os.getenv('HUM_POLL_ID')}",
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 204, f"Status code is {response.status_code}"


@allure.parent_suite("Стрічка")
@allure.suite("Створення події в курсі")
def test_create_course_event(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.course_event_draft,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Draft creation error. Status code is {response.status_code}"

    draft_dict = json.loads(response.content)
    os.environ['HUM_EVENT_ID'] = str(draft_dict["id"])

    payload = {
        "published": 1,
        "type": 4,
        "event": {
            "title": "Autotests event",
            "description": "Autotests event description",
            "started_at": 1719831603,
            "ended_at": 1719831603
        }
    }

    response = human_api.patch(
        path=f"{config.endpoint.teacher.feed_post}{os.getenv('HUM_EVENT_ID')}",
        cookies={"authToken": teacher_token},
        json=payload
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Стрічка")
@allure.suite("Видалення події в курсі")
def test_delete_course_event(config, teacher_token, human_api):
    response = human_api.delete(
        path=f"{config.endpoint.teacher.feed_post}{os.getenv('HUM_EVENT_ID')}",
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 204, f"Status code is {response.status_code}"


@allure.parent_suite("Стрічка")
@allure.suite("Перегляд стрічки класів")
def test_class_feed(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.class_feed,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Стрічка")
@allure.suite("Створення посту в класі")
def test_create_class_post(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.class_post_draft,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Draft creation error. Status code is {response.status_code}"

    draft_dict = json.loads(response.content)
    os.environ['HUM_POST_ID'] = str(draft_dict["id"])

    payload = {
        "published": 1,
        "postsContent": {
            "text": "Autotests class post"
        },
        "background": 0,
        "is_private": 0,
        "recipients": [],
        "gallery": []
    }

    response = human_api.patch(
        path=f"{config.endpoint.teacher.feed_post}{os.getenv('HUM_POST_ID')}",
        cookies={"authToken": teacher_token},
        json=payload
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Стрічка")
@allure.suite("Видалення посту в класі")
def test_delete_class_post(config, teacher_token, human_api):
    response = human_api.delete(
        path=f"{config.endpoint.teacher.feed_post}{os.getenv('HUM_POST_ID')}",
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 204, f"Status code is {response.status_code}"


@allure.parent_suite("Стрічка")
@allure.suite("Створення опитування в класі")
def test_create_class_poll(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.class_poll_draft,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Draft creation error. Status code is {response.status_code}"

    draft_dict = json.loads(response.content)
    os.environ['HUM_POLL_ID'] = str(draft_dict["id"])

    payload = {
        "published": 1,
        "type": 3,
        "poll": {
            "question": "Autotests question",
            "expired_at": f"{int(time.time()) + 80000}",
            "answers": [
                {
                    "text": "Autotests answer 1",
                    "img": ""
                },
                {
                    "text": "Autotests answer 2",
                    "img": ""
                }
            ]
        }
    }

    response = human_api.patch(
        path=f"{config.endpoint.teacher.feed_post}{os.getenv('HUM_POLL_ID')}",
        cookies={"authToken": teacher_token},
        json=payload
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Стрічка")
@allure.suite("Видалення опитування в класі")
def test_delete_class_poll(config, teacher_token, human_api):
    response = human_api.delete(
        path=f"{config.endpoint.teacher.feed_post}{os.getenv('HUM_POLL_ID')}",
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 204, f"Status code is {response.status_code}"


@allure.parent_suite("Стрічка")
@allure.suite("Створення події в класі")
def test_create_class_event(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.class_event_draft,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Draft creation error. Status code is {response.status_code}"

    draft_dict = json.loads(response.content)
    os.environ['HUM_EVENT_ID'] = str(draft_dict["id"])

    payload = {
        "published": 1,
        "type": 4,
        "event": {
            "title": "Autotests event",
            "description": "Autotests event description",
            "started_at": 1719831603,
            "ended_at": 1719831603
        }
    }

    response = human_api.patch(
        path=f"{config.endpoint.teacher.feed_post}{os.getenv('HUM_EVENT_ID')}",
        cookies={"authToken": teacher_token},
        json=payload
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Стрічка")
@allure.suite("Видалення події в класі")
def test_delete_class_event(config, teacher_token, human_api):
    response = human_api.delete(
        path=f"{config.endpoint.teacher.feed_post}{os.getenv('HUM_EVENT_ID')}",
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 204, f"Status code is {response.status_code}"
