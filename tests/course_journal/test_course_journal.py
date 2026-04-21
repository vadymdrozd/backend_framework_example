import allure


@allure.parent_suite("Оцінювання і відвідуваність")
@allure.suite("Сторінка журналу")
def test_get_course_journal(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.review_course_journal,
        cookies={"authToken": teacher_token},
    )
    assert response.status_code == 200, f"Status code is {response.status_code}"
