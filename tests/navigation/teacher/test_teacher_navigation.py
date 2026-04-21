import allure


@allure.parent_suite("Стрічка")
@allure.suite("Перегляд загальної стрічки Вчитель")
def test_get_global_feed(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.global_feed,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Календар")
@allure.suite("Календар Вчителів")
def test_get_calendar(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.calendar,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Простори")
@allure.suite("Простори Вчителя")
def test_get_my_courses(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.my_courses,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Простори")
@allure.suite("Простори Вчителя")
def test_get_facultatyvy(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.facultatyvy,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Простори")
@allure.suite("Простори Вчителя")
def test_get_gurtky(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.gurtky,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Простори")
@allure.suite("Простори Вчителя")
def test_get_gpd(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.gpd,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Простори")
@allure.suite("Простори Вчителя")
def test_get_individualni(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.individualni,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Простори")
@allure.suite("Простори Вчителя")
def test_get_my_class(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.my_class,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Простори")
@allure.suite("Простори Вчителя")
def test_get_spilnoty(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.spilnoty,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Завдання")
@allure.suite("Перелік завдань Загальні Вчителя")
def test_get_teacher_tasks(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.teachers_tasks,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Аналітика")
@allure.suite("Вчитель. Оцінки")
def test_get_analytics_grades_current(config, teacher_token, human_api):
    analytics_grades_current_endpoints = [
        config.endpoint.teacher.analytics_grades_current_average,
        config.endpoint.teacher.analytics_grades_current_performance,
        config.endpoint.teacher.analytics_grades_current_assessments,
        config.endpoint.teacher.analytics_grades_current_average_dynamics,
    ]

    status_codes = []

    for endpoint in analytics_grades_current_endpoints:
        response = human_api.get(
            path=endpoint,
            cookies={"authToken": teacher_token}
        )
        status_codes.append(response.status_code)

    assert status_codes == [200, 200, 200, 200], f"Status codes are {status_codes}"


@allure.parent_suite("Аналітика")
@allure.suite("Вчитель. Оцінки")
def test_get_analytics_grades_final_common(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.analytics_grades_final_common,
        cookies={"authToken": teacher_token},
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Аналітика")
@allure.suite("Вчитель. Коментарі")
def test_get_analytics_comments(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.analytics_comments,
        cookies={"authToken": teacher_token},
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Аналітика")
@allure.suite("Вчитель. Відвідуваність")
def test_get_analytics_attendance(config, teacher_token, human_api):
    analytics_attendance_endpoints = [
        config.endpoint.teacher.analytics_attendance_themes,
        config.endpoint.teacher.analytics_attendance_performance_dynamic_0,
        config.endpoint.teacher.analytics_attendance_performance_dynamic_2,
    ]

    status_codes = []

    for endpoint in analytics_attendance_endpoints:
        response = human_api.get(
            path=endpoint,
            cookies={"authToken": teacher_token})
        status_codes.append(response.status_code)

    assert status_codes == [200, 200, 200], f"Status codes are {status_codes}"


@allure.parent_suite("Аналітика")
@allure.suite("Вчитель. Активність")
def test_get_analytics_activity_flow_chart(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.analytics_activity_flow_chart,
        cookies={"authToken": teacher_token},
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Аналітика")
@allure.suite("Вчитель. Активність")
def test_get_analytics_activity_comparison(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.analytics_activity_comparison,
        cookies={"authToken": teacher_token},
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Аналітика")
@allure.suite("Вчитель. Відгуки")
def test_get_analytics_feedback(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.analytics_feedback,
        cookies={"authToken": teacher_token},
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"
