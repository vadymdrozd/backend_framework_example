import allure
import os
import json


@allure.parent_suite("Тести")
@allure.suite("Створення тесту")
def test_create_lesson_quiz(config, teacher_token, human_api):

    response = config.method.quiz_methods.create_lesson_quiz(
        path=config.endpoint.teacher.create_quiz,
        token=teacher_token
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"

    lesson_quiz_dict = json.loads(response.content)
    os.environ['HUM_NEW_LESSON_QUIZ_CONTENT_ID'] = str(lesson_quiz_dict["content_id"])
    os.environ['HUM_NEW_LESSON_QUIZ_ID'] = str(lesson_quiz_dict["id"])


@allure.parent_suite("Тести")
@allure.suite("Редагування параметрів тесту (штрафи, повторне проходження, прохідний бал)")
def test_update_complex_test(config, teacher_token, human_api):
    response = config.method.quiz_methods.update_lesson_quiz(
        path=f"{config.endpoint.teacher.quiz}/{os.getenv('HUM_NEW_LESSON_QUIZ_CONTENT_ID')}",
        token=teacher_token
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Тести")
@allure.suite("Видалення прохідного балу в тесті із повторним проходженням")
def test_update_passing_score(config, teacher_token, human_api):
    response = config.method.quiz_methods.update_lesson_quiz_passing_score(
        path=f"{config.endpoint.teacher.quiz}/{os.getenv('HUM_NEW_LESSON_QUIZ_CONTENT_ID')}",
        token=teacher_token
    )

    assert response.status_code == 422, f"Status code is {response.status_code}"


@allure.parent_suite("Тести")
@allure.suite("Створення питань типу Одиночний вибір")
def test_add_single_question(config, teacher_token, human_api):

    response = config.method.quiz_methods.add_single_question(
        path=config.endpoint.teacher.quiz_questions,
        token=teacher_token,
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"

    single_question_dict = json.loads(response.content)
    os.environ['HUM_SINGLE_QUESTION_ID'] = str(single_question_dict["id"])


@allure.parent_suite("Тести")
@allure.suite("Створення відповідей типу Одиночний вибір")
def test_add_single_question_answers(config, teacher_token, human_api):

    response = config.method.quiz_methods.add_single_question_answers(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_SINGLE_QUESTION_ID')}",
        token=teacher_token
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Тести")
@allure.suite("Створення питань типу Множинний вибір")
def test_add_multiple_question(config, teacher_token, human_api):

    response = config.method.quiz_methods.add_multiple_question(
        path=config.endpoint.teacher.quiz_questions,
        token=teacher_token
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"

    multiple_question_dict = json.loads(response.content)
    os.environ['HUM_MULTIPLE_QUESTION_ID'] = str(multiple_question_dict["id"])


@allure.parent_suite("Тести")
@allure.suite("Створення відповідей типу Множинний вибір")
def test_add_multiple_question_answers(config, teacher_token, human_api):

    response = config.method.quiz_methods.add_multiple_question_answers(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_MULTIPLE_QUESTION_ID')}",
        token=teacher_token
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Тести")
@allure.suite("Створення питань типу Відповідність")
def test_add_compliance_question(config, teacher_token, human_api):

    response = config.method.quiz_methods.add_compliance_questions(
        path=config.endpoint.teacher.quiz_questions,
        token=teacher_token
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"

    compliance_question_dict = json.loads(response.content)
    os.environ['HUM_COMPLIANCE_QUESTION_ID'] = str(compliance_question_dict["id"])


@allure.parent_suite("Тести")
@allure.suite("Створення відповідей типу Відповідність")
def test_add_compliance_question_answers(config, teacher_token, human_api):

    response = config.method.quiz_methods.add_compliance_question_answers(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_COMPLIANCE_QUESTION_ID')}",
        token=teacher_token
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Тести")
@allure.suite("Створення питань типу Послідовність")
def test_add_consistency_question(config, teacher_token, human_api):

    response = config.method.quiz_methods.add_consistency_question(
        path=config.endpoint.teacher.quiz_questions,
        token=teacher_token
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"

    consistency_question_dict = json.loads(response.content)
    os.environ['HUM_CONSISTENCY_QUESTION_ID'] = str(consistency_question_dict["id"])


@allure.parent_suite("Тести")
@allure.suite("Створення відповідей типу Послідовність")
def test_add_consistency_question_answers(config, teacher_token, human_api):

    response = config.method.quiz_methods.add_consistency_question_answers(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_CONSISTENCY_QUESTION_ID')}",
        token=teacher_token
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Тести")
@allure.suite("Створення питань типу Відкрите")
def test_add_opened_question(config, teacher_token, human_api):

    response = config.method.quiz_methods.add_opened_question(
        path=config.endpoint.teacher.quiz_questions,
        token=teacher_token
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"

    opened_question_dict = json.loads(response.content)
    os.environ['HUM_OPENED_QUESTION_ID'] = str(opened_question_dict["id"])


@allure.parent_suite("Тести")
@allure.suite("Публікація тесту")
def test_publish_lesson_quiz(config, teacher_token, human_api):

    response = config.method.quiz_methods.publish_lesson_quiz(
        path=config.endpoint.teacher.lesson_task_publish,
        token=teacher_token
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Тести")
@allure.suite("Видалення питань типу Одиночний вибір")
def test_delete_single_question(config, teacher_token, human_api):

    response = human_api.delete(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_SINGLE_QUESTION_ID')}",
        cookies={"authToken": teacher_token},
    )

    assert (response.status_code == 204), f"Status code is {response.status_code}"


@allure.parent_suite("Тести")
@allure.suite("Видалення питань типу Множинний вибір")
def test_delete_multiple_question(config, teacher_token, human_api):

    response = human_api.delete(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_MULTIPLE_QUESTION_ID')}",
        cookies={"authToken": teacher_token},
    )

    assert (response.status_code == 204), f"Status code is {response.status_code}"


@allure.parent_suite("Тести")
@allure.suite("Видалення питань типу Відповідність")
def test_delete_compliance_question(config, teacher_token, human_api):

    response = human_api.delete(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_COMPLIANCE_QUESTION_ID')}",
        cookies={"authToken": teacher_token},
    )

    assert (response.status_code == 204), f"Status code is {response.status_code}"


@allure.parent_suite("Тести")
@allure.suite("Видалення питань типу Послідовність")
def test_delete_consistency_question(config, teacher_token, human_api):

    response = human_api.delete(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_CONSISTENCY_QUESTION_ID')}",
        cookies={"authToken": teacher_token},
    )

    assert (response.status_code == 204), f"Status code is {response.status_code}"


@allure.parent_suite("Тести")
@allure.suite("Видалення питань типу Відкрите")
def test_delete_opened_question(config, teacher_token, human_api):

    response = human_api.delete(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_OPENED_QUESTION_ID')}",
        cookies={"authToken": teacher_token},
    )

    assert (response.status_code == 204), f"Status code is {response.status_code}"


@allure.parent_suite("Тести")
@allure.suite("Видалення тесту")
def test_delete_lesson_quiz(config, teacher_token, human_api):
    quiz_ids_array = config.method.quiz_methods.get_quiz_ids(
        path=f"{config.endpoint.teacher.theme}/{os.getenv('HUM_THEME_ID')}",
        token=teacher_token
    )

    for quiz_id in quiz_ids_array:
        response = human_api.delete(
            path=f"{config.endpoint.teacher.lesson_task}{quiz_id}",
            cookies={"authToken": teacher_token}
        )

        assert response.status_code == 204, f"Status code is {response.status_code}"
