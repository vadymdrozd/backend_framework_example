import allure
import os
import json


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Створення адмінів")
def test_create_admin(config, human_api, admin_token):
    payload = {
        "first_name": "Тест",
        "last_name": "Тест"
    }
    response = human_api.post(
        path=config.endpoint.admin.admin,
        cookies={"authToken": admin_token},
        json=payload
    )

    assert response.status_code == 200, f"Creation error. Status code is {response.status_code}"

    admin_dict = json.loads(response.content)
    os.environ['HUM_NEW_ADMIN'] = str(admin_dict["id"])


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Створення вчителів")
def test_create_teacher(config, human_api, admin_token):
    payload = {
        "first_name": "Тест",
        "last_name": "Тест"
    }
    response = human_api.post(
        path=config.endpoint.admin.teacher,
        cookies={"authToken": admin_token},
        json=payload
    )

    assert response.status_code == 200, f"Creation error. Status code is {response.status_code}"

    teacher_dict = json.loads(response.content)
    os.environ['HUM_NEW_TEACHER'] = str(teacher_dict["id"])


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Створення учнів")
def test_create_student(config, human_api, admin_token):
    payload = {
        "first_name": "Тест",
        "last_name": "Тест"
    }
    response = human_api.post(
        path=config.endpoint.admin.student,
        cookies={"authToken": admin_token},
        json=payload
    )

    assert response.status_code == 200, f"Creation error. Status code is {response.status_code}"

    student_dict = json.loads(response.content)
    os.environ['HUM_NEW_STUDENT'] = str(student_dict["id"])


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Створення класів")
def test_create_class(config, human_api, admin_token):
    payload = {
        "number": 1,
        "letter": 0,
        "head_teacher_ids": [os.getenv('HUM_TEACHER_ID')],
        "academic_year_id": os.getenv('HUM_ACADEMIC_YEAR_ID')
    }

    response = human_api.post(
        path=config.endpoint.admin.students_class,
        cookies={"authToken": admin_token},
        json=payload
    )

    assert response.status_code == 200, f"Creation error. Status code is {response.status_code}"

    class_dict = json.loads(response.content)
    os.environ['HUM_NEW_CLASS'] = str(class_dict["id"])


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Створення курсів")
def test_create_course(config, human_api, admin_token):
    payload = {
        "parent_id": os.getenv('HUM_NEW_CLASS'),
        "subject_id": 11,
        "teacher_ids": [os.getenv('HUM_TEACHER_ID')]
    }

    response = human_api.post(
        path=config.endpoint.admin.group,
        cookies={"authToken": admin_token},
        json=payload
    )

    assert response.status_code == 200, f"Creation error. Status code is {response.status_code}"

    group_dict = json.loads(response.content)
    os.environ['HUM_NEW_COURSE'] = str(group_dict["id"])


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Створення груп по предмету")
def test_create_subgroup(config, human_api, admin_token):
    payload = {
        "parent_id": os.getenv('HUM_NEW_CLASS'),
        "subject_id": 11,
        "subgroup": 1,
        "number": 1,
        "letter": 0
    }

    response = human_api.post(
        path=config.endpoint.admin.subgroup,
        cookies={"authToken": admin_token},
        json=payload
    )

    assert response.status_code == 200, f"Creation error. Status code is {response.status_code}"

    subgroup_dict = json.loads(response.content)
    os.environ['HUM_NEW_SUBGROUP'] = str(subgroup_dict["id"])


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Додавання учнів в клас")
def test_add_student_to_class(config, human_api, admin_token):
    response = human_api.post(
        path=f"{config.endpoint.admin.add_user_to_group}/{os.getenv('HUM_NEW_CLASS')}/{os.getenv('HUM_GROUP_ROLE_STUDENT')}",
        cookies={"authToken": admin_token},
        json={"recipients": [os.getenv('HUM_NEW_STUDENT')]}
    )

    assert response.status_code == 201, f"Adding error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Додавання учнів в групу по предмету")
def test_add_student_to_subgroup(config, human_api, admin_token):
    response = human_api.post(
        path=f"{config.endpoint.admin.add_user_to_group}/{os.getenv('HUM_NEW_SUBGROUP')}/{os.getenv('HUM_GROUP_ROLE_STUDENT')}",
        cookies={"authToken": admin_token},
        json={"recipients": [os.getenv('HUM_NEW_STUDENT')]}
    )

    assert response.status_code == 201, f"Adding error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Видалення учнів з групи по предмету")
def test_delete_student_from_subgroup(config, human_api, admin_token):
    response = human_api.post(
        path=f"{config.endpoint.admin.delete_user_from_group}/{os.getenv('HUM_NEW_SUBGROUP')}/{os.getenv('HUM_GROUP_ROLE_STUDENT')}",
        cookies={"authToken": admin_token},
        json={"recipients": [os.getenv('HUM_NEW_STUDENT')]}
    )

    assert response.status_code == 201, f"Deleting error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Видалення учнів з класу")
def test_delete_student_from_class(config, human_api, admin_token):
    response = human_api.post(
        path=f"{config.endpoint.admin.delete_user_from_group}/{os.getenv('HUM_NEW_CLASS')}/{os.getenv('HUM_GROUP_ROLE_STUDENT')}",
        cookies={"authToken": admin_token},
        json={"recipients": [os.getenv('HUM_NEW_STUDENT')]}
    )

    assert response.status_code == 201, f"Deleting error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Призначення класних керівників")
def test_assign_head_teacher(config, human_api, admin_token):
    response = human_api.patch(
        path=f"{config.endpoint.admin.students_class}/{os.getenv('HUM_NEW_CLASS')}",
        cookies={"authToken": admin_token},
        json={
            "head_teacher_ids": [
                os.getenv('HUM_NEW_TEACHER'),
                os.getenv('HUM_TEACHER_ID')
            ]
        }
    )

    assert response.status_code == 200, f"Assigning error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Видалення вчителів")
def test_delete_teacher(config, human_api, admin_token):
    response = human_api.patch(
        path=f"{config.endpoint.admin.teacher}/{os.getenv('HUM_NEW_TEACHER')}",
        cookies={"authToken": admin_token},
        json={"status": 2}
    )

    assert response.status_code == 200, f"Deletion error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Видалення учнів")
def test_delete_student(config, human_api, admin_token):
    response = human_api.patch(
        path=f"{config.endpoint.admin.student}/{os.getenv('HUM_NEW_STUDENT')}",
        cookies={"authToken": admin_token},
        json={"status": 2}
    )

    assert response.status_code == 200, f"Deletion error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Видалення адмінів")
def test_delete_admin(config, human_api, admin_token):
    response = human_api.patch(
        path=f"{config.endpoint.admin.admin}/{os.getenv('HUM_NEW_ADMIN')}",
        cookies={"authToken": admin_token},
        json={"status": 2}
    )

    assert response.status_code == 200, f"Deletion error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Видалення груп по предмету")
def test_delete_subgroup(config, human_api, admin_token):
    response = human_api.delete(
        path=f"{config.endpoint.admin.subgroup}/{os.getenv('HUM_NEW_SUBGROUP')}",
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 204, f"Deletion error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Видалення курсів")
def test_delete_course(config, human_api, admin_token):
    response = human_api.delete(
        path=f"{config.endpoint.admin.group}/{os.getenv('HUM_NEW_COURSE')}",
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 204, f"Deletion error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Видалення класів")
def test_delete_class(config, human_api, admin_token):
    response = human_api.delete(
        path=f"{config.endpoint.admin.students_class}/{os.getenv('HUM_NEW_CLASS')}",
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 204, f"Deletion error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Створення семестрів")
def test_create_semester_1(config, human_api, admin_token):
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

    assert response.status_code == 200, f"Creation error. Status code is {response.status_code}"

    semester_dict = json.loads(response.content)
    os.environ['HUM_NEW_SEMESTER_1'] = str(semester_dict["id"])


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Створення семестрів")
def test_create_semester_2(config, human_api, admin_token):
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

    assert response.status_code == 200, f"Creation error. Status code is {response.status_code}"

    semester_dict = json.loads(response.content)
    os.environ['HUM_NEW_SEMESTER_2'] = str(semester_dict["id"])


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Створення семестрів")
def test_create_semester_1_error(config, human_api, admin_token):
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

    assert response.status_code == 422, f"Error. Semester created despite another one exists. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Створення семестрів")
def test_create_semester_2_error(config, human_api, admin_token):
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

    assert response.status_code == 422, f"Error. Semester created despite another one exists. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Видалення семестрів")
def test_delete_semester_1(config, human_api, admin_token):
    response = human_api.delete(
        path=f"{config.endpoint.admin.academic_semester}/{os.getenv('HUM_NEW_SEMESTER_1')}",
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 204, f"Deletion error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Видалення семестрів")
def test_delete_semester_2(config, human_api, admin_token):
    response = human_api.delete(
        path=f"{config.endpoint.admin.academic_semester}/{os.getenv('HUM_NEW_SEMESTER_2')}",
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 204, f"Deletion error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Створення розкладу занять")
def test_create_schedule(config, human_api, admin_token):
    payload = {
        "academic_year_id": os.getenv('HUM_ACADEMIC_YEAR_ID'),
        "name": "autotest_schedule",
        "date_start": "1693515600",
        "date_finish": "1717102800"
    }
    response = human_api.post(
        path=config.endpoint.admin.schedule_helper_containers,
        cookies={"authToken": admin_token},
        json=payload
    )

    assert response.status_code == 200, f"Creation error. Status code is {response.status_code}"

    schedule_dict = json.loads(response.content)
    os.environ['HUM_NEW_SCHEDULE'] = str(schedule_dict["id"])


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Видалення розкладу занять")
def test_delete_schedule(config, human_api, admin_token):
    response = human_api.delete(
        path=f"{config.endpoint.admin.schedule_helper_containers}/{os.getenv('HUM_NEW_SCHEDULE')}",
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 204, f"Deletion error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Створення розкладу дзвінків")
def test_create_period(config, human_api, admin_token):
    payload = {
        "start_at": 32400,
        "finish_at": 36000,
        "number": 2,
        "group_number": 2,
        "name": "",
        "academic_year_id": os.getenv('HUM_ACADEMIC_YEAR_ID')
    }
    response = human_api.post(
        path=config.endpoint.admin.period,
        cookies={"authToken": admin_token},
        json=payload
    )

    assert response.status_code == 201, f"Creation error. Status code is {response.status_code}"

    period_dict = json.loads(response.content)
    os.environ['HUM_NEW_PERIOD'] = str(period_dict["id"])


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Видалення розкладу дзвінків")
def test_delete_period(config, human_api, admin_token):
    response = human_api.delete(
        path=f"{config.endpoint.admin.period}/{os.getenv('HUM_NEW_PERIOD')}",
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 204, f"Deletion error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Планування уроку в розкладі")
def test_create_lesson_in_schedule(config, human_api, admin_token):
    payload = {
        "week": 2,
        "group_id": os.getenv('HUM_COURSE_ID'),
        "user_id": os.getenv('HUM_TEACHER_ID'),
        "classroom_id": None,
        "event_type": 0,
        "event_name": "",
        "recurrence_period_start_date": None,
        "recurrence_period_end_date": None,
        "planing_type": 1,
        "container_id": os.getenv('HUM_CONTAINER_ID'),
        "day_of_week": 0,
        "event_start_date": "2024-05-28 05:00:00",
        "event_end_date": "2024-05-28 06:00:00"
    }

    response = human_api.post(
        path=config.endpoint.admin.schedule_helper,
        cookies={"authToken": admin_token},
        json=payload
    )

    assert response.status_code == 200, f"Creation error. Status code is {response.status_code}"

    lesson_dict = json.loads(response.content)
    os.environ['HUM_NEW_LESSON'] = str(lesson_dict["id"])


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Видалення уроку із розкладу")
def test_delete_lesson_in_schedule(config, human_api, admin_token):
    response = human_api.delete(
        path=f"{config.endpoint.admin.schedule_helper}/{os.getenv('HUM_NEW_LESSON')}",
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 204, f"Deletion error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Створення заміни")
def test_create_replacement_teacher(config, human_api, admin_token):
    payload = [
        {
            "lesson_event_id": os.getenv('HUM_LESSON_EVENT_ID'),
            "old_teacher_id": os.getenv('HUM_TEACHER_ID'),
            "new_teacher_id": os.getenv('HUM_TEACHER_ID_2'),
            "comment": "",
            "type": 0
        }
    ]

    response = human_api.post(
        path=config.endpoint.admin.replacement_teachers_multiple_create,
        cookies={"authToken": admin_token},
        json=payload
    )

    assert response.status_code == 201, f"Creation error. Status code is {response.status_code}"

    response = human_api.get(
        path=config.endpoint.admin.replacement_teachers,
        cookies={"authToken": admin_token}
    )

    replacement_dict = json.loads(response.content)
    os.environ['HUM_NEW_REPLACEMENT'] = str(replacement_dict[0]["id"])


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Видалення заміни")
def test_delete_replacement_teacher(config, human_api, admin_token):
    response = human_api.delete(
        path=f"{config.endpoint.admin.replacement_teachers}/{os.getenv('HUM_NEW_REPLACEMENT')}",
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 204, f"Deletion error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Створення заміни по вакансії")
def test_create_replacement_teacher(config, human_api, admin_token):
    payload = [
        {
            "lesson_event_id": os.getenv('HUM_LESSON_EVENT_ID'),
            "old_teacher_id": os.getenv('HUM_TEACHER_ID'),
            "new_teacher_id": os.getenv('HUM_TEACHER_ID_2'),
            "comment": "",
            "type": 1
        }
    ]

    response = human_api.post(
        path=config.endpoint.admin.replacement_teachers_multiple_create,
        cookies={"authToken": admin_token},
        json=payload
    )

    assert response.status_code == 201, f"Creation error. Status code is {response.status_code}"

    response = human_api.get(
        path=config.endpoint.admin.replacement_teachers,
        cookies={"authToken": admin_token}
    )

    replacement_dict = json.loads(response.content)
    os.environ['HUM_NEW_REPLACEMENT'] = str(replacement_dict[0]["id"])


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Видалення заміни по вакансії")
def test_delete_replacement_teacher(config, human_api, admin_token):
    response = human_api.delete(
        path=f"{config.endpoint.admin.replacement_teachers}/{os.getenv('HUM_NEW_REPLACEMENT')}",
        cookies={"authToken": admin_token}
    )

    assert response.status_code == 204, f"Deletion error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Створення наборів компетентностей")
def test_create_competence_kit(config, human_api, admin_token):
    payload = {
        "name": "Autotests competence",
        "parallels": [
            7
        ]
    }

    response = human_api.post(
        path=config.endpoint.admin.competence_kits,
        cookies={"authToken": admin_token},
        json=payload
    )

    assert response.status_code == 200, f"Creation error. Status code is {response.status_code}"

    competence_kit_dict = json.loads(response.content)
    os.environ['HUM_NEW_COMPETENCE_KIT'] = str(competence_kit_dict["id"])


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Створення дублікату наборів компетентностей")
def test_create_duplicate_competence_kit(config, human_api, admin_token):
    payload = {
        "name": "Autotests competence",
        "parallels": [
            7
        ]
    }

    response = human_api.post(
        path=config.endpoint.admin.competence_kits,
        cookies={"authToken": admin_token},
        json=payload
    )

    assert response.status_code == 422, f"Duplicate creation error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Створення категорії набору компетентностей для курсу")
def test_create_competence_course_category(config, human_api, admin_token):
    payload = {
        "name": "Autotests competence category for course",
        "type": 1,
        "index": None,
        "kit_id": os.getenv('HUM_NEW_COMPETENCE_KIT'),
        "parent_id": None
    }

    response = human_api.post(
        path=config.endpoint.admin.competence_industries,
        cookies={"authToken": admin_token},
        json=payload
    )

    assert response.status_code == 200, f"Creation error. Status code is {response.status_code}"

    course_category_dict = json.loads(response.content)
    os.environ['HUM_NEW_COMPETENCE_COURSE_CATEGORY'] = str(course_category_dict["id"])


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Створення підкатегорії набору компетентностей для курсу")
def test_create_competence_course_subcategory(config, human_api, admin_token):
    payload = {
        "name": "Autotests course competence subcategory",
        "kit_id": os.getenv('HUM_NEW_COMPETENCE_KIT'),
        "parent_id": os.getenv('HUM_NEW_COMPETENCE_COURSE_CATEGORY'),
        "type": 1
    }

    response = human_api.post(
        path=config.endpoint.admin.competence_industries,
        cookies={"authToken": admin_token},
        json=payload
    )

    assert response.status_code == 200, f"Creation error. Status code is {response.status_code}"

    course_subcategory_dict = json.loads(response.content)
    os.environ['HUM_NEW_COMPETENCE_COURSE_SUBCATEGORY'] = str(course_subcategory_dict["id"])


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Створення компетентностей для курсу")
def test_create_course_competence(config, human_api, admin_token):
    payload = {
        "name": "Autotests course competence",
        "industry_id": os.getenv('HUM_NEW_COMPETENCE_COURSE_SUBCATEGORY')
    }

    response = human_api.post(
        path=config.endpoint.admin.competencies,
        cookies={"authToken": admin_token},
        json=payload
    )

    assert response.status_code == 200, f"Creation error. Status code is {response.status_code}"

    course_competence_dict = json.loads(response.content)
    os.environ['HUM_NEW_COURSE_COMPETENCE'] = str(course_competence_dict["id"])


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Видалення компетентностей курсу")
def test_delete_course_competence(config, human_api, admin_token):

    response = human_api.delete(
        path=f"{config.endpoint.admin.competencies}/{os.getenv('HUM_NEW_COURSE_COMPETENCE')}",
        cookies={"authToken": admin_token},
    )

    assert response.status_code == 204, f"Deletion error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Видалення підкатегорії набору компетентностей курсу")
def test_delete_competence_course_subcategory(config, human_api, admin_token):

    response = human_api.delete(
        path=f"{config.endpoint.admin.competence_industries}/{os.getenv('HUM_NEW_COMPETENCE_COURSE_SUBCATEGORY')}",
        cookies={"authToken": admin_token},
    )

    assert response.status_code == 204, f"Deletion error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Видалення категорії набору компетентностей курсу")
def test_delete_competence_course_category(config, human_api, admin_token):

    response = human_api.delete(
        path=f"{config.endpoint.admin.competence_industries}/{os.getenv('HUM_NEW_COMPETENCE_COURSE_CATEGORY')}",
        cookies={"authToken": admin_token},
    )

    assert response.status_code == 204, f"Deletion error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Створення категорії набору компетентностей для класу")
def test_create_competence_class_category(config, human_api, admin_token):
    payload = {
        "name": "Autotests competence category for class",
        "type": 0,
        "index": None,
        "kit_id": os.getenv('HUM_NEW_COMPETENCE_KIT'),
        "parent_id": None
    }

    response = human_api.post(
        path=config.endpoint.admin.competence_industries,
        cookies={"authToken": admin_token},
        json=payload
    )

    assert response.status_code == 200, f"Creation error. Status code is {response.status_code}"

    class_category_dict = json.loads(response.content)
    os.environ['HUM_NEW_COMPETENCE_CLASS_CATEGORY'] = str(class_category_dict["id"])


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Створення підкатегорії набору компетентностей для класу")
def test_create_competence_class_subcategory(config, human_api, admin_token):
    payload = {
        "name": "Autotests class competence subcategory",
        "kit_id": os.getenv('HUM_NEW_COMPETENCE_KIT'),
        "parent_id": os.getenv('HUM_NEW_COMPETENCE_CLASS_CATEGORY'),
        "type": 0
    }

    response = human_api.post(
        path=config.endpoint.admin.competence_industries,
        cookies={"authToken": admin_token},
        json=payload
    )

    assert response.status_code == 200, f"Creation error. Status code is {response.status_code}"

    class_subcategory_dict = json.loads(response.content)
    os.environ['HUM_NEW_COMPETENCE_CLASS_SUBCATEGORY'] = str(class_subcategory_dict["id"])


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Створення компетентностей для класу")
def test_create_class_competence(config, human_api, admin_token):
    payload = {
        "name": "Autotests class competence",
        "industry_id": os.getenv('HUM_NEW_COMPETENCE_CLASS_SUBCATEGORY')
    }

    response = human_api.post(
        path=config.endpoint.admin.competencies,
        cookies={"authToken": admin_token},
        json=payload
    )

    assert response.status_code == 200, f"Creation error. Status code is {response.status_code}"

    class_competence_dict = json.loads(response.content)
    os.environ['HUM_NEW_CLASS_COMPETENCE'] = str(class_competence_dict["id"])


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Видалення компетентностей класу")
def test_delete_class_competence(config, human_api, admin_token):

    response = human_api.delete(
        path=f"{config.endpoint.admin.competencies}/{os.getenv('HUM_NEW_CLASS_COMPETENCE')}",
        cookies={"authToken": admin_token},
    )

    assert response.status_code == 204, f"Deletion error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Видалення підкатегорії набору компетентностей класу")
def test_delete_competence_class_subcategory(config, human_api, admin_token):

    response = human_api.delete(
        path=f"{config.endpoint.admin.competence_industries}/{os.getenv('HUM_NEW_COMPETENCE_CLASS_SUBCATEGORY')}",
        cookies={"authToken": admin_token},
    )

    assert response.status_code == 204, f"Deletion error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Видалення категорії набору компетентностей класу")
def test_delete_competence_class_category(config, human_api, admin_token):

    response = human_api.delete(
        path=f"{config.endpoint.admin.competence_industries}/{os.getenv('HUM_NEW_COMPETENCE_CLASS_CATEGORY')}",
        cookies={"authToken": admin_token},
    )

    assert response.status_code == 204, f"Deletion error. Status code is {response.status_code}"


@allure.parent_suite("Адміністрування закладу")
@allure.suite("Видалення наборів компетентностей")
def test_delete_competence_kit(config, human_api, admin_token):

    response = human_api.delete(
        path=f"{config.endpoint.admin.competence_kits}/{os.getenv('HUM_NEW_COMPETENCE_KIT')}",
        cookies={"authToken": admin_token},
    )

    assert response.status_code == 204, f"Deletion error. Status code is {response.status_code}"
