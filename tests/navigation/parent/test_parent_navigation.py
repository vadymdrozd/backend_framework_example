import allure
import os


@allure.parent_suite("Реєстрація і Авторизація в системі")
@allure.suite("Вхід батьків в профіль дитини")
def test_parent_in_student(config, parent_token, human_api):
    response = human_api.post(
        path=config.endpoint.parent.parent_in_student,
        cookies={"authToken": parent_token}
    )

    assert response.status_code == 201, f"Status code is {response.status_code}"

    os.environ['AUTH_TOKEN'] = response.cookies["authToken"]
    os.environ['PARENT_ID_TOKEN'] = response.cookies["parentId"]


@allure.parent_suite("Стрічка")
@allure.suite("Перегляд загальної стрічки Батьки")
def test_get_global_feed(config, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.global_feed,
        cookies={"authToken": os.getenv('AUTH_TOKEN')}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Календар")
@allure.suite("Календар Батьків")
def test_get_calendar(config, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.calendar,
        cookies={"authToken": os.getenv('AUTH_TOKEN')}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Простори")
@allure.suite("Простори Батьків")
def test_get_my_courses(config, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.my_courses,
        cookies={"authToken": os.getenv('AUTH_TOKEN')}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Простори")
@allure.suite("Простори Батьків")
def test_get_facultatyvy(config, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.facultatyvy,
        cookies={"authToken": os.getenv('AUTH_TOKEN')}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Простори")
@allure.suite("Простори Батьків")
def test_get_gurtky(config, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.gurtky,
        cookies={"authToken": os.getenv('AUTH_TOKEN')}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Простори")
@allure.suite("Простори Батьків")
def test_get_gpd(config, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.gpd,
        cookies={"authToken": os.getenv('AUTH_TOKEN')}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Простори")
@allure.suite("Простори Батьків")
def test_get_individualni(config, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.individualni,
        cookies={"authToken": os.getenv('AUTH_TOKEN')}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Простори")
@allure.suite("Простори Батьків")
def test_get_my_class(config, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.my_class,
        cookies={"authToken": os.getenv('AUTH_TOKEN')}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Простори")
@allure.suite("Простори Батьків")
def test_get_spilnoty(config, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.spilnoty,
        cookies={"authToken": os.getenv('AUTH_TOKEN')}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Завдання")
@allure.suite("Перелік завдань Загальні Батьків")
def test_get_student_tasks(config, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.students_tasks,
        cookies={"authToken": os.getenv('AUTH_TOKEN')}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Аналітика")
@allure.suite("Батьки. Оцінки")
def test_get_analytics_grades_current(config, human_api):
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
            cookies={"authToken": os.getenv('AUTH_TOKEN')}
        )
        status_codes.append(response.status_code)

    assert status_codes == [200, 200, 200, 200], f"Status codes are {status_codes}"


@allure.parent_suite("Аналітика")
@allure.suite("Батьки. Коментарі до уроків")
def test_get_analytics_lessons_comments(config, human_api):
    response = human_api.get(
        path=config.endpoint.parent.analytics_lessons_comments,
        cookies={"authToken": os.getenv('AUTH_TOKEN')}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Аналітика")
@allure.suite("Батьки. Коментарі щоденні")
def test_get_analytics_daily_comments(config, human_api):
    response = human_api.get(
        path=config.endpoint.parent.analytics_daily_comments,
        cookies={
            "authToken": os.getenv('AUTH_TOKEN'),
            "parentId": os.getenv('PARENT_ID_TOKEN')
        }
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Аналітика")
@allure.suite("Батьки. Коментарі щотижневі")
def test_get_analytics_weekly_comments(config, human_api):
    response = human_api.get(
        path=config.endpoint.parent.analytics_weekly_comments,
        cookies={
            "authToken": os.getenv('AUTH_TOKEN'),
            "parentId": os.getenv('PARENT_ID_TOKEN')
        }
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Аналітика")
@allure.suite("Батьки. Коментарі курсів")
def test_get_analytics_courses_comments(config, human_api):
    response = human_api.get(
        path=config.endpoint.parent.analytics_courses_comments,
        cookies={
            "authToken": os.getenv('AUTH_TOKEN'),
            "parentId": os.getenv('PARENT_ID_TOKEN')
        }
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Аналітика")
@allure.suite("Батьки. Відвідуванисть")
def test_get_analytics_attendance(config, human_api):
    analytics_attendance_endpoints = [
        config.endpoint.pupil.analytics_attendance_themes,
        config.endpoint.pupil.analytics_attendance_performance_dynamic_0,
        config.endpoint.pupil.analytics_attendance_performance_dynamic_2,
    ]

    status_codes = []

    for endpoint in analytics_attendance_endpoints:
        response = human_api.get(
            path=endpoint,
            cookies={"authToken": os.getenv('AUTH_TOKEN')}
        )
        status_codes.append(response.status_code)

    assert status_codes == [200, 200, 200], f"Status codes are {status_codes}"


@allure.parent_suite("Аналітика")
@allure.suite("Батьки. Активність")
def test_get_analytics_activity_flow_chart(config, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.analytics_activity_flow_chart,
        cookies={"authToken": os.getenv('AUTH_TOKEN')}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Аналітика")
@allure.suite("Батьки. Активність")
def test_get_analytics_activity_comparison(config, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.analytics_activity_comparison,
        cookies={"authToken": os.getenv('AUTH_TOKEN')}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Аналітика")
@allure.suite("Батьки. Відгуки")
def test_get_analytics_feedback(config, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.analytics_feedback,
        cookies={"authToken": os.getenv('AUTH_TOKEN')}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Аналітика")
@allure.suite("Батьки. Табель")
def test_get_analytics_report_card(config, human_api):
    response = human_api.get(
        path=config.endpoint.pupil.report_card,
        cookies={"authToken": os.getenv('AUTH_TOKEN')}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"
