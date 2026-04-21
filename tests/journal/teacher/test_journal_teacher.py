import os
import pytest
import allure
import json


@allure.parent_suite("Звітність")
@allure.suite("Setup")
def test_create_semesters(config, human_api, admin_token):
    payload = {
        "academic_year_id": os.getenv('HUM_ACADEMIC_YEAR_ID'),
        "number": 1,
        "date_start": "1693515600",
        "date_end": "1703973600"
    }
    response = human_api.post(
        path=config.endpoint.admin.academic_semester,
        cookies={"authToken": admin_token},
        json=payload
    )

    semester_dict = json.loads(response.content)
    os.environ['HUM_NEW_SEMESTER_1'] = str(semester_dict["id"])

    payload = {
        "academic_year_id": os.getenv('HUM_ACADEMIC_YEAR_ID'),
        "number": 2,
        "date_end": "1717102800",
        "date_start": "1704060000"
    }
    response = human_api.post(
        path=config.endpoint.admin.academic_semester,
        cookies={"authToken": admin_token},
        json=payload
    )

    semester_dict = json.loads(response.content)
    os.environ['HUM_NEW_SEMESTER_2'] = str(semester_dict["id"])


@allure.parent_suite("Звітність")
@allure.suite("Формування класного журналу")
@pytest.mark.journal_teacher
def test_class_journal_general(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.class_journal_general,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Формування окремих розділів класного журналу")
@pytest.mark.journal_teacher
def test_class_journal_students_details(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.class_journal_students_details,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Формування окремих розділів класного журналу")
@pytest.mark.journal_teacher
def test_class_journal_health(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.class_journal_health,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Формування окремих розділів класного журналу")
@pytest.mark.journal_teacher
def test_class_journal_attendance_accounting(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.class_journal_attendance_accounting,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Формування окремих розділів класного журналу")
@pytest.mark.journal_teacher
def test_class_journal_assessment_accounting(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.class_journal_assessment_accounting,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Формування журналу факультативів")
@pytest.mark.journal_teacher
def test_facultative_journal_general(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.facultative_journal_general,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Формування окремих розділів журналу факультативів")
@pytest.mark.journal_teacher
def test_facultative_journal_students_movements(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.facultative_journal_students_movements,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Формування журналу гуртків")
@pytest.mark.journal_teacher
def test_school_club_journal_general(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.school_club_journal_general,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Формування окремих розділів журналу гуртків")
@pytest.mark.journal_teacher
def test_school_club_journal_info(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.school_club_journal_info,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Формування окремих розділів журналу гуртків")
@pytest.mark.journal_teacher
def test_school_club_journal_work_plan(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.school_club_journal_work_plan,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Формування окремих розділів журналу гуртків")
@pytest.mark.journal_teacher
def test_school_club_journal_students_info(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.school_club_journal_students_info,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Формування окремих розділів журналу гуртків")
@pytest.mark.journal_teacher
def test_school_club_journal_attendance_accounting(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.school_club_journal_attendance_accounting,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Формування окремих розділів журналу гуртків")
@pytest.mark.journal_teacher
def test_school_club_journal_mass_social_work(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.school_club_journal_mass_social_work,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Формування окремих розділів журналу гуртків")
@pytest.mark.journal_teacher
def test_school_club_journal_finished_works(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.school_club_journal_finished_works,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Формування окремих розділів журналу гуртків")
@pytest.mark.journal_teacher
def test_school_club_journal_help_managers(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.school_club_journal_help_managers,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Формування журналу ГПД")
@pytest.mark.journal_teacher
def test_gpd_journal_general(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.gpd_journal_general,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Формування окремих розділів журналу ГПД")
@pytest.mark.journal_teacher
def test_gpd_journal_modes_and_teachers_details(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.gpd_journal_modes_and_teachers_details,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Формування окремих розділів журналу ГПД")
@pytest.mark.journal_teacher
def test_gpd_journal_students_associations(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.gpd_journal_students_associations,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Формування окремих розділів журналу ГПД")
@pytest.mark.journal_teacher
def test_gpd_journal_remarks(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.gpd_journal_remarks,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Формування інд. журналу")
@pytest.mark.journal_teacher
def test_individual_courses_general(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.individual_courses_general,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Формування окремих розділів інд. журналу")
@pytest.mark.journal_teacher
def test_individual_courses_summary(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.individual_courses_summary,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Формування окремих розділів інд. журналу")
@pytest.mark.journal_teacher
def test_individual_courses_assessment_accounting(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.individual_courses_assessment_accounting,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Формування окремих розділів інд. журналу")
@pytest.mark.journal_teacher
def test_individual_courses_educational_work(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.individual_courses_educational_work,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Формування окремих розділів інд. журналу")
@pytest.mark.journal_teacher
def test_individual_courses_group_work_and_parents(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.individual_courses_group_work_and_parents,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Формування окремих розділів інд. журналу")
@pytest.mark.journal_teacher
def test_individual_courses_report_card(config, teacher_token, human_api):
    response = human_api.get(
        path=config.endpoint.teacher.individual_courses_report_card,
        cookies={"authToken": teacher_token}
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Звітність")
@allure.suite("Teardown")
def test_delete_semester(config, human_api, admin_token):
    human_api.delete(
        path=f"{config.endpoint.admin.academic_semester}/{os.getenv('HUM_NEW_SEMESTER_1')}",
        cookies={"authToken": admin_token}
    )

    human_api.delete(
        path=f"{config.endpoint.admin.academic_semester}/{os.getenv('HUM_NEW_SEMESTER_2')}",
        cookies={"authToken": admin_token}
    )
