import os

import allure


@allure.parent_suite("Персональні ліцензії")
@allure.suite("Перехід до поп-апу розширеної версії")
def test_get_users_premium_requests(config, teacher_token, human_api):

    response = human_api.get(
        path=config.endpoint.teacher.users_premium_requests,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Персональні ліцензії")
@allure.suite("Перехід до поп-апу ліцензій")
def test_get_tariffs(config, teacher_token, human_api):

    response = human_api.get(
        path=config.endpoint.teacher.tariffs,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Персональні ліцензії")
@allure.suite("Перехід до поп-апу ліцензій")
def test_get_tariffs_pupil(config, pupil_token, human_api):

    response = human_api.get(
        path=config.endpoint.teacher.tariffs,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Персональні ліцензії")
@allure.suite("Кнопка \"Придбати\"")
def test_buy_tariff_button(config, teacher_token, human_api):

    response = human_api.post(
        path=config.endpoint.teacher.buy_tariff,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


"""Треба переробити у звʼязку із зміною ендпоінтів"""


@allure.parent_suite("Персональні ліцензії")
@allure.suite("Прилінкувати заклад")
def test_link_license(config, teacher_token, human_api):
    pass

#     payload = {
#     "id": os.getenv('HUM_LICENSE_ID'),
#     "user_institution_id": os.getenv('HUM_TEACHER_ID')
# }
#
#     response = human_api.patch(
#         path=config.endpoint.teacher.link_tariff,
#         cookies={"authToken": teacher_token},
#         json=payload
#     )
#
#     assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Персональні ліцензії")
@allure.suite("Відлінкувати заклад")
def test_unlink_license(config, teacher_token, human_api):
    pass

#     payload = {
#     "id": os.getenv('HUM_LICENSE_ID')
# }
#
#     response = human_api.patch(
#         path=config.endpoint.teacher.unlink_tariff,
#         cookies={"authToken": teacher_token},
#         json=payload
#     )
#
#     assert response.status_code == 200, f"Status code is {response.status_code}"
