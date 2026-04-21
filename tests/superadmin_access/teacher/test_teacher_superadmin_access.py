import pytest
import allure
import os


@allure.parent_suite("Обмеження доступу")
@allure.suite("Вчителя до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_humany_logs(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.humany_logs,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Вчителя до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_features(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.features,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Вчителя до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_actyvnosti(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.actyvnosti,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Вчителя до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_slovari_mova(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.slovari_mova,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Вчителя до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_relizy_bunkeru(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.relizy_bunkeru,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Вчителя до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_plany_pidpysok(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.plany_pidpysok,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Вчителя до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_plany_pidpysok_features(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.plany_pidpysok_features,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Вчителя до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_plany_pidpysok_zaklady(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.plany_pidpysok_zaklady,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Вчителя до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_plany_pidpysok_nalashtuvannya(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.plany_pidpysok_nalashtuvannya,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Вчителя до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_support_predmety(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.support_predmety,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Вчителя до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_support_kody(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.support_kody,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Вчителя до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_support_zzso(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.support_zzso,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Вчителя до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_support_zzso_kartka_zakladu(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.support_zzso_kartka_zakladu + os.getenv('HUM_INSTITUTION_ID'),
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Вчителя до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_support_zzso_kartka_zakladu_all_tariff_plans(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.support_zzso_kartka_zakladu_all_tariff_plans,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Вчителя до суперадмінки")
def test_get_superadmin_support_upravlinnya_osvity(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.support_upravlinnya_osvity,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Вчителя до суперадмінки")
def test_get_superadmin_support_importy(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.support_importy,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Вчителя до суперадмінки")
def test_get_superadmin_designer_predmety(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.designer_predmety,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Вчителя до суперадмінки")
def test_get_superadmin_designer_gallery(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.designer_gallery,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Вчителя до суперадмінки")
def test_get_superadmin_integracii_klyuchi(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.integracii_klyuchi,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Вчителя до суперадмінки")
def test_get_superadmin_integracii_aikom(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.integracii_aikom,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"
