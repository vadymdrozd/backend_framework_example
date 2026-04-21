import pytest
import allure
import os


@allure.parent_suite("Обмеження доступу")
@allure.suite("Батьків до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_humany_logs(config, parent_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.humany_logs,
        cookies={"authToken": parent_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Батьків до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_features(config, parent_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.features,
        cookies={"authToken": parent_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Батьків до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_actyvnosti(config, parent_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.actyvnosti,
        cookies={"authToken": parent_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Батьків до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_slovari_mova(config, parent_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.slovari_mova,
        cookies={"authToken": parent_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Батьків до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_relizy_bunkeru(config, parent_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.relizy_bunkeru,
        cookies={"authToken": parent_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Батьків до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_plany_pidpysok(config, parent_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.plany_pidpysok,
        cookies={"authToken": parent_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Батьків до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_plany_pidpysok_features(config, parent_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.plany_pidpysok_features,
        cookies={"authToken": parent_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Батьків до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_plany_pidpysok_zaklady(config, parent_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.plany_pidpysok_zaklady,
        cookies={"authToken": parent_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Батьків до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_plany_pidpysok_nalashtuvannya(config, parent_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.plany_pidpysok_nalashtuvannya,
        cookies={"authToken": parent_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Батьків до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_support_predmety(config, parent_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.support_predmety,
        cookies={"authToken": parent_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Батьків до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_support_kody(config, parent_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.support_kody,
        cookies={"authToken": parent_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Батьків до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_support_zzso(config, parent_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.support_zzso,
        cookies={"authToken": parent_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Батьків до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_support_zzso_kartka_zakladu(config, parent_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.support_zzso_kartka_zakladu + os.getenv('HUM_INSTITUTION_ID'),
        cookies={"authToken": parent_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Батьків до суперадмінки")
@pytest.mark.navigation
def test_get_superadmin_support_zzso_kartka_zakladu_all_tariff_plans(config, parent_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.support_zzso_kartka_zakladu_all_tariff_plans,
        cookies={"authToken": parent_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Батьків до суперадмінки")
def test_get_superadmin_support_upravlinnya_osvity(config, parent_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.support_upravlinnya_osvity,
        cookies={"authToken": parent_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Батьків до суперадмінки")
def test_get_superadmin_support_importy(config, parent_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.support_importy,
        cookies={"authToken": parent_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Батьків до суперадмінки")
def test_get_superadmin_designer_predmety(config, parent_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.designer_predmety,
        cookies={"authToken": parent_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Батьків до суперадмінки")
def test_get_superadmin_designer_gallery(config, parent_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.designer_gallery,
        cookies={"authToken": parent_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Батьків до суперадмінки")
def test_get_superadmin_integracii_klyuchi(config, parent_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.integracii_klyuchi,
        cookies={"authToken": parent_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Обмеження доступу")
@allure.suite("Батьків до суперадмінки")
def test_get_superadmin_integracii_aikom(config, parent_token, human_api):
    response = human_api.get(
        path=config.endpoint.superadmin.integracii_aikom,
        cookies={"authToken": parent_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"
