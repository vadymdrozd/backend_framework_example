import allure
import os
import json


@allure.parent_suite("Сценарії по квізам")
@allure.suite("Створення тесту з різними видами питань")
def test_create_complex_test(config, teacher_token, human_api):
    response = config.method.quiz_methods.create_lesson_quiz(
        path=config.endpoint.teacher.create_quiz,
        token=teacher_token
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"

    lesson_quiz_dict = json.loads(response.content)
    os.environ['HUM_NEW_LESSON_QUIZ_CONTENT_ID'] = str(lesson_quiz_dict["content_id"])
    os.environ['HUM_NEW_LESSON_QUIZ_ID'] = str(lesson_quiz_dict["id"])

    response = config.method.quiz_methods.add_single_question(
        path=config.endpoint.teacher.quiz_questions,
        token=teacher_token,
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"

    single_question_dict = json.loads(response.content)
    os.environ['HUM_SINGLE_QUESTION_ID'] = str(single_question_dict["id"])

    response = config.method.quiz_methods.add_single_question_answers(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_SINGLE_QUESTION_ID')}",
        token=teacher_token
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"

    response = config.method.quiz_methods.add_multiple_question(
        path=config.endpoint.teacher.quiz_questions,
        token=teacher_token
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"

    multiple_question_dict = json.loads(response.content)
    os.environ['HUM_MULTIPLE_QUESTION_ID'] = str(multiple_question_dict["id"])

    response = config.method.quiz_methods.add_multiple_question_answers(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_MULTIPLE_QUESTION_ID')}",
        token=teacher_token
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"

    response = config.method.quiz_methods.add_compliance_questions(
        path=config.endpoint.teacher.quiz_questions,
        token=teacher_token
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"

    compliance_question_dict = json.loads(response.content)
    os.environ['HUM_COMPLIANCE_QUESTION_ID'] = str(compliance_question_dict["id"])

    response = config.method.quiz_methods.add_compliance_question_answers(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_COMPLIANCE_QUESTION_ID')}",
        token=teacher_token
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"

    response = config.method.quiz_methods.add_consistency_question(
        path=config.endpoint.teacher.quiz_questions,
        token=teacher_token
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"

    consistency_question_dict = json.loads(response.content)
    os.environ['HUM_CONSISTENCY_QUESTION_ID'] = str(consistency_question_dict["id"])

    response = config.method.quiz_methods.add_consistency_question_answers(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_CONSISTENCY_QUESTION_ID')}",
        token=teacher_token
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"

    response = config.method.quiz_methods.add_opened_question(
        path=config.endpoint.teacher.quiz_questions,
        token=teacher_token
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"

    opened_question_dict = json.loads(response.content)
    os.environ['HUM_OPENED_QUESTION_ID'] = str(opened_question_dict["id"])


@allure.parent_suite("Сценарії по квізам")
@allure.suite("Редагування питання тесту. Одиночний вибір")
def test_update_single_question(config, teacher_token, human_api):
    response = config.method.quiz_methods.update_single_question(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_SINGLE_QUESTION_ID')}",
        token=teacher_token,
        title=1
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Сценарії по квізам")
@allure.suite("Редагування відповідей тесту. Одиночний вибір")
def test_update_single_answers(config, teacher_token, human_api):
    response = config.method.quiz_methods.update_single_question_answers(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_SINGLE_QUESTION_ID')}",
        token=teacher_token,
        answer_title=1
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Сценарії по квізам")
@allure.suite("Редагування питання тесту. Множинний вибір")
def test_update_multiple_question(config, teacher_token, human_api):
    response = config.method.quiz_methods.update_multiple_question(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_MULTIPLE_QUESTION_ID')}",
        token=teacher_token,
        title=1
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Сценарії по квізам")
@allure.suite("Редагування відповідей тесту. Множинний вибір")
def test_update_multiple_answers(config, teacher_token, human_api):
    response = config.method.quiz_methods.update_multiple_question_answers(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_MULTIPLE_QUESTION_ID')}",
        token=teacher_token,
        answer_title=1
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Сценарії по квізам")
@allure.suite("Редагування питання тесту. Відповідність")
def test_update_compliance_question(config, teacher_token, human_api):
    response = config.method.quiz_methods.update_compliance_question(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_COMPLIANCE_QUESTION_ID')}",
        token=teacher_token,
        title=1
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Сценарії по квізам")
@allure.suite("Редагування відповідей тесту. Відповідність")
def test_update_test_compliance_answers(config, teacher_token, human_api):
    response = config.method.quiz_methods.update_compliance_question_answers(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_COMPLIANCE_QUESTION_ID')}",
        token=teacher_token,
        answer_title=1
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Сценарії по квізам")
@allure.suite("Редагування питання тесту. Відповідність")
def test_update_consistency_question(config, teacher_token, human_api):
    response = config.method.quiz_methods.update_consistency_question(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_CONSISTENCY_QUESTION_ID')}",
        token=teacher_token,
        title=1
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Сценарії по квізам")
@allure.suite("Редагування відповідей тесту. Послідовність")
def test_update_test_consistency_answers(config, teacher_token, human_api):
    response = config.method.quiz_methods.update_consistency_question_answers(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_CONSISTENCY_QUESTION_ID')}",
        token=teacher_token,
        answer_title=1
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Сценарії по квізам")
@allure.suite("Редагування питання тесту. Відкрите")
def test_update_opened_question(config, teacher_token, human_api):
    response = config.method.quiz_methods.update_opened_question(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_OPENED_QUESTION_ID')}",
        token=teacher_token,
        title=1
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Сценарії по квізам")
@allure.suite("Публікація тесту")
def test_publish_complex_question(config, teacher_token, human_api):
    response = config.method.quiz_methods.publish_lesson_quiz(
        path=config.endpoint.teacher.lesson_task_publish,
        token=teacher_token
    )

    assert response.status_code == 200, f"Status code is {response.status_code}"


@allure.parent_suite("Сценарії по квізам")
@allure.suite("Редагування питання тесту після публікації. Одиночний вибір")
def test_update_single_question_after_publish(config, teacher_token, human_api):
    response = config.method.quiz_methods.update_single_question(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_SINGLE_QUESTION_ID')}",
        token=teacher_token,
        title=2
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Сценарії по квізам")
@allure.suite("Редагування відповідей тесту після публікації. Одиночний вибір")
def test_update_single_answers_after_publish(config, teacher_token, human_api):
    response = config.method.quiz_methods.update_single_question_answers(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_SINGLE_QUESTION_ID')}",
        token=teacher_token,
        answer_title=2
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Сценарії по квізам")
@allure.suite("Редагування питання тесту після публікації. Множинний вибір")
def test_update_multiple_question_after_publish(config, teacher_token, human_api):
    response = config.method.quiz_methods.update_multiple_question(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_MULTIPLE_QUESTION_ID')}",
        token=teacher_token,
        title=2
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Сценарії по квізам")
@allure.suite("Редагування відповідей тесту після публікації. Множинний вибір")
def test_update_multiple_answers_after_publish(config, teacher_token, human_api):
    response = config.method.quiz_methods.update_multiple_question_answers(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_MULTIPLE_QUESTION_ID')}",
        token=teacher_token,
        answer_title=2
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Сценарії по квізам")
@allure.suite("Редагування питання тесту після публікації. Відповідність")
def test_update_compliance_question_after_publish(config, teacher_token, human_api):
    response = config.method.quiz_methods.update_compliance_question(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_COMPLIANCE_QUESTION_ID')}",
        token=teacher_token,
        title=2
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Сценарії по квізам")
@allure.suite("Редагування відповідей тесту після публікації. Відповідність")
def test_update_test_compliance_answers_after_publish(config, teacher_token, human_api):
    response = config.method.quiz_methods.update_compliance_question_answers(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_COMPLIANCE_QUESTION_ID')}",
        token=teacher_token,
        answer_title=2
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Сценарії по квізам")
@allure.suite("Редагування питання тесту після публікації. Відповідність")
def test_update_consistency_question_after_publish(config, teacher_token, human_api):
    response = config.method.quiz_methods.update_consistency_question(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_CONSISTENCY_QUESTION_ID')}",
        token=teacher_token,
        title=2
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Сценарії по квізам")
@allure.suite("Редагування відповідей тесту після публікації. Послідовність")
def test_update_test_consistency_answers_after_publish(config, teacher_token, human_api):
    response = config.method.quiz_methods.update_consistency_question_answers(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_CONSISTENCY_QUESTION_ID')}",
        token=teacher_token,
        answer_title=2
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


@allure.parent_suite("Сценарії по квізам")
@allure.suite("Редагування питання тесту після публікації. Відкрите")
def test_update_opened_question_after_publish(config, teacher_token, human_api):
    response = config.method.quiz_methods.update_opened_question(
        path=f"{config.endpoint.teacher.quiz_questions}/{os.getenv('HUM_OPENED_QUESTION_ID')}",
        token=teacher_token,
        title=2
    )

    assert (response.status_code == 200), f"Status code is {response.status_code}"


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
