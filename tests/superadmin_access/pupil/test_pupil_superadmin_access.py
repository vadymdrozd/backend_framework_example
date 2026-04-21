import pytest
import allure
import os


@allure.parent_suite("Обмеження доступу")
@allure.suite("Учня до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_humany_logs(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.humany_logs,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Учня до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_features(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.features,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Учня до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_actyvnosti(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.actyvnosti,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Учня до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_slovari_mova(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.slovari_mova,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Учня до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_relizy_bunkeru(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.relizy_bunkeru,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Учня до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_plany_pidpysok(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.plany_pidpysok,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Учня до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_plany_pidpysok_features(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.plany_pidpysok_features,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Учня до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_plany_pidpysok_zaklady(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.plany_pidpysok_zaklady,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Учня до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_plany_pidpysok_nalashtuvannya(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.plany_pidpysok_nalashtuvannya,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Учня до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_support_predmety(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.support_predmety,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Учня до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_support_kody(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.support_kody,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Учня до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_support_zzso(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.support_zzso,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Учня до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_support_zzso_kartka_zakladu(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.support_zzso_kartka_zakladu + os.getenv('HUM_INSTITUTION_ID'),
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Учня до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_support_zzso_kartka_zakladu_all_tariff_plans(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.support_zzso_kartka_zakladu_all_tariff_plans,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Учня до суперадмінки")
def test_get_superadmin_support_upravlinnya_osvity(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.support_upravlinnya_osvity,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Учня до суперадмінки")
def test_get_superadmin_support_importy(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.support_importy,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Учня до суперадмінки")
def test_get_superadmin_designer_predmety(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.designer_predmety,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Учня до суперадмінки")
def test_get_superadmin_designer_gallery(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.designer_gallery,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Учня до суперадмінки")
def test_get_superadmin_integracii_klyuchi(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.integracii_klyuchi,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Учня до суперадмінки")
def test_get_superadmin_integracii_aikom(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.integracii_aikom,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"
