import allure


@allure.parent_suite("Стрічка")
@allure.suite("Перегляд загальної стрічки Учень")
def test_get_global_feed(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.global_feed,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Календар")
@allure.suite("Календар Учнів")
def test_get_calendar(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.calendar,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Простори")
@allure.suite("Простори Учня")
def test_get_my_courses(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.my_courses,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Простори")
@allure.suite("Простори Учня")
def test_get_facultatyvy(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.facultatyvy,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Простори")
@allure.suite("Простори Учня")
def test_get_gurtky(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.gurtky,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Простори")
@allure.suite("Простори Учня")
def test_get_gpd(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.gpd,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Простори")
@allure.suite("Простори Учня")
def test_get_individualni(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.individualni,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Простори")
@allure.suite("Простори Учня")
def test_get_my_class(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.my_class,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Простори")
@allure.suite("Простори Учня")
def test_get_spilnoty(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.spilnoty,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Завдання")
@allure.suite("Перелік завдань Загальні Учня")
def test_get_student_tasks(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.students_tasks,
        cookies={"authToken": pupil_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Аналітика")
@allure.suite("Учень. Оцінки")
def test_get_analytics_grades_current(config, pupil_token, human_api):
    analytics_grades_current_endpoints = [
        config.endpoint.pupil.analytics_grades_current_average,
        config.endpoint.pupil.analytics_grades_current_performance,
        config.endpoint.pupil.analytics_grades_current_assessments,
        config.endpoint.pupil.analytics_grades_current_average_dynamics,
    ]

    status_codes = []

    for endpoint in analytics_grades_current_endpoints:
        response = human_api.get(
            path=endpoint,
            cookies={"authToken": pupil_token}
        )
        status_codes.append(response.status_code)

    assert status_codes == [200, 200, 200, 200], f"Status codes are {status_codes}"


@allure.parent_suite("Аналітика")
@allure.suite("Учень. Коментарі")
def test_get_analytics_comments(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.analytics_comments,
        cookies={"authToken": pupil_token},
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Аналітика")
@allure.suite("Учень. Відвідуваність")
def test_get_analytics_attendance(config, pupil_token, human_api):
    analytics_attendance_endpoints = [
        config.endpoint.pupil.analytics_attendance_themes,
        config.endpoint.pupil.analytics_attendance_performance_dynamic_0,
        config.endpoint.pupil.analytics_attendance_performance_dynamic_2,
    ]

    status_codes = []

    for endpoint in analytics_attendance_endpoints:
        response = human_api.get(
            path=endpoint,
            cookies={"authToken": pupil_token})
        status_codes.append(response.status_code)

    assert status_codes == [200, 200, 200], f"Status codes are {status_codes}"


@allure.parent_suite("Аналітика")
@allure.suite("Учень. Активність")
def test_get_analytics_activity_flow_chart(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.analytics_activity_flow_chart,
        cookies={"authToken": pupil_token},
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Аналітика")
@allure.suite("Учень. Активність")
def test_get_analytics_activity_comparison(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.analytics_activity_comparison,
        cookies={"authToken": pupil_token},
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Аналітика")
@allure.suite("Учень. Відгуки")
def test_get_analytics_feedback(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.analytics_feedback,
        cookies={"authToken": pupil_token},
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Аналітика")
@allure.suite("Учень. Табель")
def test_get_analytics_report_card(config, pupil_token, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.report_card,
        cookies={"authToken": pupil_token},
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"
