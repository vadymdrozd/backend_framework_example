import allure
import os


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Доступність розділів")
def test_get_profile(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.profile + os.getenv('HUM_INSTITUTION_ID'),
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Доступність розділів")
def test_get_profile_with_incorrect_institution_id(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.profile + os.getenv('HUM_FORBIDDEN_INSTITUTION_ID'),
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 403, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Перегляд просторів")
def test_get_prostory_clasy(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.prostory_clasy,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Перегляд просторів")
def test_get_prostory_grupy(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.prostory_grupy,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Перегляд просторів")
def test_get_prostory_kursy(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.prostory_kursy,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Перегляд просторів")
def test_get_prostory_facultatyvy(config, admin_token, human_api):
    responseresponse = human_api.get(
        path=config.endpoint.admin.prostory_facultatyvy,
        cookies={"authToken": admin_token}
    )

    assert responseresponse.status_code == 200, f"Status code is {responseresponse.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Перегляд просторів")
def test_get_prostory_gurtky(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.prostory_gurtky,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Перегляд просторів")
def test_get_prostory_gpd(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.prostory_gpd,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Перегляд просторів")
def test_get_prostory_indyvidualni(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.prostory_indyvidualni,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Перегляд просторів")
def test_get_prostory_spilnoty(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.prostory_spilnoty,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Перегляд користувачів")
def test_get_korystuvachi_vykladachi(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.korystuvachi_vykladachi,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Перегляд користувачів")
def test_get_korystuvachi_uchni(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.korystuvachi_uchni,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Перегляд користувачів")
def test_get_korystuvachi_administratory(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.korystuvachi_administratory,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Перегляд користувачів")
def test_get_korystuvachi_vybuly(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.korystuvachi_vybuly,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Перегляд користувачів")
def test_get_korystuvachi_vidhyleni(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.korystuvachi_vidhyleni,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Перегляд розкладу")
def test_get_rozklad_zanyat(config, admin_token, human_api):
    rozklad_zanyat_endpoints = [
        config.endpoint.admin.rozklad_teacher,
        config.endpoint.admin.rozklad_subjects,
        config.endpoint.admin.rozklad_schedule_helper
    ]

    status_codes = []

    for endpoint in rozklad_zanyat_endpoints:
        response = human_api.get(
            path=endpoint,
            cookies={"authToken": admin_token}
        )
        status_codes.append(response.status_code)

    assert status_codes == [200, 200, 200], f"Status codes are {status_codes}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Перегляд розкладу")
def test_get_rozklad_zaminy_ta_vakansii(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.rozklad_zaminy_ta_vakansii,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Перегляд розкладу")
def test_get_rozklad_dzvinkiv(config, admin_token, human_api):
    responseresponse = human_api.get(
        path=config.endpoint.admin.rozklad_dzvinkiv,
        cookies={"authToken": admin_token}
    )

    assert responseresponse.status_code == 200, f"Status code is {responseresponse.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Доступність розділів")
def test_get_settings_navchalni_roky(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.settings_navchalni_roky,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Доступність розділів")
def test_get_settings_predmety(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.settings_predmety,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Доступність розділів")
def test_get_settings_audytorii(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.settings_audytorii,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Доступність розділів")
def test_get_settings_ocinuvannya_rozrah(config, admin_token, human_api):
    settings_ocinuvannya_rozrah_endpoints = [
        config.endpoint.admin.settings_ocinuvannya_rozrah_activity_type,
        config.endpoint.admin.settings_ocinuvannya_rozrah_activity_type_coeff,
        config.endpoint.admin.settings_ocinuvannya_rozrah_activity_category_coeff,
        config.endpoint.admin.settings_ocinuvannya_rozrah_attendance_coeff
    ]

    status_codes = []

    for endpoint in settings_ocinuvannya_rozrah_endpoints:
        response = human_api.get(
            path=endpoint,
            cookies={"authToken": admin_token}
        )

        status_codes.append(response.status_code)

    assert status_codes == [200, 200, 200, 200], f"Status codes are {status_codes}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Доступність розділів")
def test_get_analytics_grades_current(config, admin_token, human_api):
    analytics_grades_current_endpoints = [
        config.endpoint.admin.analytics_grades_current_average,
        config.endpoint.admin.analytics_grades_current_performance,
        config.endpoint.admin.analytics_grades_current_assessments,
        config.endpoint.admin.analytics_grades_current_average_dynamics
    ]

    status_codes = []

    for endpoint in analytics_grades_current_endpoints:
        response = human_api.get(
            path=endpoint,
            cookies={"authToken": admin_token}
        )
        status_codes.append(response.status_code)

    assert status_codes == [200, 200, 200, 200], f"Status codes are {status_codes}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Доступність розділів")
def test_get_analytics_grades_final_common(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.analytics_grades_final_common,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Доступність розділів")
def test_get_analytics_comments(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.analytics_comments,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Доступність розділів")
def test_get_analytics_attendance(config, admin_token, human_api):
    analytics_attendance_endpoints = [
        config.endpoint.admin.analytics_attendance_themes,
        config.endpoint.admin.analytics_attendance_performance_dynamic_0,
        config.endpoint.admin.analytics_attendance_performance_dynamic_2
    ]

    status_codes = []

    for endpoint in analytics_attendance_endpoints:
        response = human_api.get(
            path=endpoint,
            cookies={"authToken": admin_token}
        )
        status_codes.append(response.status_code)

    assert status_codes == [200, 200, 200], f"Status codes are {status_codes}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Доступність розділів")
def test_get_analytics_activity_flow_chart(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.analytics_activity_flow_chart,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Доступність розділів")
def test_get_analytics_activity_comparison(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.analytics_activity_comparison,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Доступність розділів")
def test_get_analytics_feedback(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.analytics_feedback,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Доступність розділів")
def test_get_dokumentoobig_nakazy_uchniv(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.dokumentoobig_nakazy_uchniv,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Доступність розділів")
def test_get_dokumentoobig_nakazy_vykladachiv(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.dokumentoobig_nakazy_vykladachiv,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Доступність розділів")
def test_get_dokumentoobig_rishennya_pedrady(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.dokumentoobig_rishennya_pedrady,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Доступність розділів")
def test_get_dokumentoobig_moderaciya_ochikuyut_zatverdzhennya(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.dokumentoobig_moderaciya_ochikuyut_zatverdzhennya,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Доступність розділів")
def test_get_dokumentoobig_moderaciya_archiv(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.dokumentoobig_moderaciya_archiv,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Доступність розділів")
def test_get_dokumentoobig_zapyty_vidkryti(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.dokumentoobig_zapyty_vidkryti,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Доступність розділів")
def test_get_dokumentoobig_zapyty_zakryti(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.dokumentoobig_zapyty_zakryti,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Доступність розділів")
def test_get_dokumentoobig_aikom(config, admin_token, human_api):
    response = human_api.get(
        path=config.endpoint.admin.dokumentoobig_aikom,
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"
