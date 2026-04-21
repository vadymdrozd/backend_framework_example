import allure


@allure.parent_suite("Звітність")
@allure.suite("Формування журналу замін")
def test_create_semesters(config, human_api, admin_token):
    response = human_api.get(
        path=config.endpoint.admin.missed_and_replaced_lessons,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"
