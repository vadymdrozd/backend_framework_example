import json
import os
import datetime
import allure

from requests import Response

from utils.api_client import ApiClient
from typing import List
from dotenv import load_dotenv

load_dotenv()
human_api = ApiClient(base_url=os.getenv("HUM_BASE_URL"))


class QuizMethods:

    @staticmethod
    def get_quiz_ids(path, token) -> List:
        """
        Method for getting quiz ids from lesson
        :param path: a lesson endpoint
        :param token: a user cookie token
        :return: an array with the quiz ids
        """
        response = human_api.get(
            path=path,
            cookies={"authToken": token}
        )

        lesson_dict = json.loads(response.content)

        quiz_ids_array = []

        for task in range(len(lesson_dict["lesson_tasks"])):
            if lesson_dict["lesson_tasks"][task]["type"]["name"] == "Тест":
                quiz_ids_array.append(lesson_dict["lesson_tasks"][task]["id"])

        return quiz_ids_array

    @staticmethod
    def create_lesson_quiz(path, token) -> Response:
        start_date = datetime.datetime.now() - datetime.timedelta(days=1)
        end_date = start_date + datetime.timedelta(days=1)

        payload = {
            "quiz": {
                "start_date": start_date.strftime('%Y-%m-%d %H:%M:%S'),
                "end_date": end_date.strftime('%Y-%m-%d %H:%M:%S'),
                "duration": None,
                "available_after_quiz_id": "",
                "description": "",
                "passing_score": 10,
                "repeat_pass": False,
                "control_test": 0,
                "penalty_for_incorrect_answer_in_matching": 0,
                "penalty_for_incorrect_answer_in_multiple_answers": 0,
                "penalty_for_incorrect_answer_in_sequence": 0
            }
        }

        response = human_api.post(
            path=path,
            cookies={"authToken": token},
            json=payload
        )

        return response

    @staticmethod
    def update_lesson_quiz(path, token) -> Response:
        start_date = datetime.datetime.now()
        end_date = start_date + datetime.timedelta(days=1)

        payload = {
            "start_date": start_date.strftime('%Y-%m-%d %H:%M:%S'),
            "end_date": end_date.strftime('%Y-%m-%d %H:%M:%S'),
            "duration": None,
            "available_after_quiz_id": "",
            "description": "",
            "passing_score": 12,
            "repeat_pass": True,
            "control_test": 0,
            "penalty_for_incorrect_answer_in_matching": 2,
            "penalty_for_incorrect_answer_in_multiple_answers": 2,
            "penalty_for_incorrect_answer_in_sequence": 2
        }

        response = human_api.patch(
            path=path,
            cookies={"authToken": token},
            json=payload
        )

        return response

    @staticmethod
    def update_lesson_quiz_passing_score(path, token, passing_score="") -> Response:
        start_date = datetime.datetime.now()
        end_date = start_date + datetime.timedelta(days=1)

        payload = {
            "start_date": start_date.strftime('%Y-%m-%d %H:%M:%S'),
            "end_date": end_date.strftime('%Y-%m-%d %H:%M:%S'),
            "duration": None,
            "available_after_quiz_id": "",
            "description": "",
            "passing_score": passing_score,
            "repeat_pass": True,
            "control_test": 0,
            "penalty_for_incorrect_answer_in_matching": 2,
            "penalty_for_incorrect_answer_in_multiple_answers": 2,
            "penalty_for_incorrect_answer_in_sequence": 2
        }

        response = human_api.patch(
            path=path,
            cookies={"authToken": token},
            json=payload
        )

        return response

    @staticmethod
    @allure.step('Створення питання типу Одиночний вибір')
    def add_single_question(path: str, token: str) -> Response:
        payload = {
            "title": "Autotests single question",
            "type": 0,
            "score": 1,
            "answers": [{"title": ""},
                        {"title": ""}],
            "questionAnswers": [[0]],
            "scoringMode": 0,
            "subQuestions": [],
            "quiz_id": os.getenv('HUM_NEW_LESSON_QUIZ_CONTENT_ID')
        }

        response = human_api.post(
            path=path,
            cookies={"authToken": token},
            json=payload
        )

        single_question_dict = json.loads(response.content)
        os.environ['HUM_SINGLE_QUESTION_ID_2'] = str(single_question_dict["id"])

        return response

    @staticmethod
    @allure.step('Редагування питання типу Одиночний вибір')
    def update_single_question(path: str, token: str, title: str) -> Response:
        title_value = ""
        if title == 1:
            title_value = "<p>Autotests single question edited</p>"
        if title == 2:
            title_value = "<p>Autotests single question edited after publication</p>"

        payload = {
            "title": f"{title_value}",
            "answers": [
                {
                    "title": "<p>1</p>",
                    "letter": "А",
                    "correct": 1
                },
                {
                    "title": "<p>2</p>",
                    "letter": "Б",
                    "correct": 0
                }
            ],
            "questionAnswers": [[0]],
            "mediaLinks": [],
            "subQuestions": {},
            "validationMessage": ""
        }

        response = human_api.patch(
            path=path,
            cookies={"authToken": token},
            json=payload
        )

        return response

    @staticmethod
    @allure.step('Створення відповіді типу Одиночний вибір')
    def add_single_question_answers(path: str, token: str) -> Response:
        payload = {
            "answers": [
                {
                    "title": "<p>1</p>",
                    "letter": "А",
                    "correct": 1
                },
                {
                    "title": "<p>2</p>",
                    "letter": "Б",
                    "correct": 0
                }
            ],
            "questionAnswers": [[0]],
            "mediaLinks": [],
            "subQuestions": {},
            "validationMessage": ""
        }

        response = human_api.patch(
            path=path,
            cookies={"authToken": token},
            json=payload
        )

        return response

    @staticmethod
    @allure.step('Редагування відповіді типу Одиночний вибір')
    def update_single_question_answers(path: str, token: str, answer_title: str) -> Response:
        answer_title_value = ""
        if answer_title == 1:
            answer_title_value = "<p>2 edited</p>"
        if answer_title == 2:
            answer_title_value = "<p>2 edited after publication</p>"

        payload = {
            "answers": [
                {
                    "title": "<p>1</p>",
                    "letter": "А",
                    "correct": 1
                },
                {
                    "title": f"{answer_title_value}",
                    "letter": "Б",
                    "correct": 0
                }
            ],
            "questionAnswers": [[0]],
            "mediaLinks": [],
            "subQuestions": {},
            "validationMessage": ""
        }

        response = human_api.patch(
            path=path,
            cookies={"authToken": token},
            json=payload
        )

        return response

    @staticmethod
    @allure.step('Створення питання типу Множинний вибір')
    def add_multiple_question(path: str, token: str) -> Response:
        payload = {
            "title": "Autotests multiple question",
            "type": 2,
            "score": 1,
            "answers": [{"title": ""},
                        {"title": ""}],
            "questionAnswers": [[0]],
            "scoringMode": 0,
            "subQuestions": [],
            "quiz_id": os.getenv('HUM_NEW_LESSON_QUIZ_CONTENT_ID')
        }

        response = human_api.post(
            path=path,
            cookies={"authToken": token},
            json=payload
        )

        return response

    @staticmethod
    @allure.step('Редагування питання типу Множинний вибір')
    def update_multiple_question(path: str, token: str, title: str) -> Response:
        title_value = ""
        if title == 1:
            title_value = "<p>Autotests multiple question edited</p>"
        if title == 2:
            title_value = "<p>Autotests multiple question edited after publication</p>"

        payload = {
            "title": f"{title_value}",
            "answers": [
                {
                    "title": "<p>1</p>",
                    "letter": "А",
                    "correct": 1
                },
                {
                    "title": "<p>2</p>",
                    "letter": "Б",
                    "correct": 0
                }
            ],
            "questionAnswers": [[0]],
            "mediaLinks": [],
            "subQuestions": {},
            "validationMessage": ""
        }

        response = human_api.patch(
            path=path,
            cookies={"authToken": token},
            json=payload
        )

        return response

    @staticmethod
    @allure.step('Створення відповіді типу Множинний вибір')
    def add_multiple_question_answers(path: str, token: str) -> Response:
        payload = {
            "answers": [
                {
                    "title": "<p>1</p>",
                    "letter": "А",
                    "correct": 1
                },
                {
                    "title": "<p>2</p>",
                    "letter": "Б",
                    "correct": 0
                }
            ],
            "questionAnswers": [[0]],
            "mediaLinks": [],
            "subQuestions": {},
            "validationMessage": ""
        }

        response = human_api.patch(
            path=path,
            cookies={"authToken": token},
            json=payload
        )

        return response

    @staticmethod
    @allure.step('Редагування відповіді типу Множинний вибір')
    def update_multiple_question_answers(path: str, token: str, answer_title: str) -> Response:
        answer_title_value = ""
        if answer_title == 1:
            answer_title_value = "<p>2 edited</p>"
        if answer_title == 2:
            answer_title_value = "<p>2 edited after publication</p>"

        payload = {
            "answers": [
                {
                    "title": "<p>1</p>",
                    "letter": "А",
                    "correct": 1
                },
                {
                    "title": f"{answer_title_value}",
                    "letter": "Б",
                    "correct": 0
                }
            ],
            "questionAnswers": [[0]],
            "mediaLinks": [],
            "subQuestions": {},
            "validationMessage": ""
        }

        response = human_api.patch(
            path=path,
            cookies={"authToken": token},
            json=payload
        )

        return response

    @staticmethod
    @allure.step('Створення питання типу Відповідність')
    def add_compliance_questions(path: str, token: str) -> Response:
        payload = {
            "title": "Autotests compliance question",
            "type": 4,
            "score": 4,
            "answers": [{"title": ""},
                        {"title": ""},
                        {"title": ""},
                        {"title": ""},
                        {"title": ""}],
            "questionAnswers": [],
            "scoringMode": 0,
            "subQuestions": [{"title": ""},
                             {"title": ""},
                             {"title": ""},
                             {"title": ""}],
            "quiz_id": os.getenv('HUM_NEW_LESSON_QUIZ_CONTENT_ID')
        }

        response = human_api.post(
            path=path,
            cookies={"authToken": token},
            json=payload
        )

        return response

    @staticmethod
    @allure.step('Редагування питання типу Відповідність')
    def update_compliance_question(path: str, token: str, title: str) -> Response:
        title_value = ""
        if title == 1:
            title_value = "<p>Autotests compliance question edited</p>"
        if title == 2:
            title_value = "<p>Autotests compliance question edited after publication</p>"

        payload = {
            "title": f"{title_value}",
            "answers": [
                {
                    "title": "<p>Autotests right 1</p>",
                    "letter": "А",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests right 2</p>",
                    "letter": "Б",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests right 3</p>",
                    "letter": "В",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests right 4</p>",
                    "letter": "Г",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests right 5</p>",
                    "letter": "Д",
                    "correct": 0
                }
            ],
            "questionAnswers": [[0], [1], [2], [3]],
            "mediaLinks": [],
            "subQuestions": [
                {
                    "title": "<p>Autotests left 1</p>",
                    "letter": "А",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests left 2</p>",
                    "letter": "Б",
                    "correct": 1
                },
                {

                    "title": "<p>Autotests left 3</p>",
                    "letter": "В",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests left 4</p>",
                    "scoring_mode": 0,
                    "letter": "Г",
                    "correct": 1
                }
            ],
            "validationMessage": ""
        }

        response = human_api.patch(
            path=path,
            cookies={"authToken": token},
            json=payload
        )

        return response

    @staticmethod
    @allure.step('Створення відповіді типу Відповідність')
    def add_compliance_question_answers(path: str, token: str) -> Response:
        payload = {
            "answers": [
                {
                    "title": "<p>Autotests right 1</p>",
                    "letter": "А",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests right 2</p>",
                    "letter": "Б",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests right 3</p>",
                    "letter": "В",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests right 4</p>",
                    "letter": "Г",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests right 5</p>",
                    "letter": "Д",
                    "correct": 0
                }
            ],
            "questionAnswers": [[0], [1], [2], [3]],
            "mediaLinks": [],
            "subQuestions": [
                {
                    "title": "<p>Autotests left 1</p>",
                    "letter": "А",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests left 2</p>",
                    "letter": "Б",
                    "correct": 1
                },
                {

                    "title": "<p>Autotests left 3</p>",
                    "letter": "В",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests left 4</p>",
                    "scoring_mode": 0,
                    "letter": "Г",
                    "correct": 1
                }
            ],
            "validationMessage": ""
        }

        response = human_api.patch(
            path=path,
            cookies={"authToken": token},
            json=payload
        )

        return response

    @staticmethod
    @allure.step('Редагування відповіді типу Відповідність')
    def update_compliance_question_answers(path: str, token: str, answer_title: str) -> Response:
        answer_title_value = ""
        if answer_title == 1:
            answer_title_value = "<p>Autotests right 1 edited</p>"
        if answer_title == 2:
            answer_title_value = "<p>Autotests right 1 edited after publication</p>"

        payload = {
            "answers": [
                {
                    "title": f"{answer_title_value}",
                    "letter": "А",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests right 2</p>",
                    "letter": "Б",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests right 3</p>",
                    "letter": "В",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests right 4</p>",
                    "letter": "Г",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests right 5</p>",
                    "letter": "Д",
                    "correct": 0
                }
            ],
            "questionAnswers": [[0], [1], [2], [3]],
            "mediaLinks": [],
            "subQuestions": [
                {
                    "title": "<p>Autotests left 6</p>",
                    "letter": "А",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests left 2</p>",
                    "letter": "Б",
                    "correct": 1
                },
                {

                    "title": "<p>Autotests left 3</p>",
                    "letter": "В",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests left 4</p>",
                    "scoring_mode": 0,
                    "letter": "Г",
                    "correct": 1
                }
            ],
            "validationMessage": ""
        }

        response = human_api.patch(
            path=path,
            cookies={"authToken": token},
            json=payload
        )

        return response

    @staticmethod
    @allure.step('Створення питання типу Послідовність')
    def add_consistency_question(path: str, token: str) -> Response:
        payload = {
            "title": "Autotests consistency question",
            "type": 5,
            "score": 5,
            "answers": [{"title": ""},
                        {"title": ""},
                        {"title": ""},
                        {"title": ""},
                        {"title": ""}],
            "questionAnswers": [],
            "scoringMode": 0,
            "subQuestions": [],
            "quiz_id": os.getenv('HUM_NEW_LESSON_QUIZ_CONTENT_ID')
        }

        response = human_api.post(
            path=path,
            cookies={"authToken": token},
            json=payload
        )

        return response

    @staticmethod
    @allure.step('Редагування питання типу Послідовність')
    def update_consistency_question(path: str, token: str, title: str) -> Response:
        title_value = ""
        if title == 1:
            title_value = "<p>Autotests consistency question edited</p>"
        if title == 2:
            title_value = "<p>Autotests consistency question edited after publication</p>"

        payload = {
            "type": 5,
            "title": f"{title_value}",
            "score": 5,
            "answers": [
                {
                    "title": "<p>Autotests answer 1</p>",
                    "letter": "А",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests answer 2</p>",
                    "letter": "Б",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests answer 3</p>",
                    "letter": "В",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests answer 4</p>",
                    "letter": "Г",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests answer 5</p>",
                    "letter": "Д",
                    "correct": 1
                }
            ],
            "questionAnswers": [[0], [1], [2], [3], [4]],
            "mediaLinks": [],
            "subQuestions": {},
            "validationMessage": ""
        }
        response = human_api.patch(
            path=path,
            cookies={"authToken": token},
            json=payload
        )

        return response

    @staticmethod
    @allure.step('Створення відповіді типу Послідовність')
    def add_consistency_question_answers(path: str, token: str) -> Response:
        payload = {
            "type": 5,
            "score": 5,
            "answers": [
                {
                    "title": "<p>Autotests answer 1</p>",
                    "letter": "А",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests answer 2</p>",
                    "letter": "Б",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests answer 3</p>",
                    "letter": "В",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests answer 4</p>",
                    "letter": "Г",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests answer 5</p>",
                    "letter": "Д",
                    "correct": 1
                }
            ],
            "questionAnswers": [[0], [1], [2], [3], [4]],
            "mediaLinks": [],
            "subQuestions": {},
            "validationMessage": ""
        }
        response = human_api.patch(
            path=path,
            cookies={"authToken": token},
            json=payload
        )

        return response

    @staticmethod
    @allure.step('Редагування відповіді типу Послідовність')
    def update_consistency_question_answers(path: str, token: str, answer_title: str) -> Response:
        answer_title_value = ""
        if answer_title == 1:
            answer_title_value = "<p>Autotests answer 1 edited</p>"
        if answer_title == 2:
            answer_title_value = "<p>Autotests answer 1 edited after publication</p>"

        payload = {
            "type": 5,
            "score": 5,
            "answers": [
                {
                    "title": f"{answer_title_value}",
                    "letter": "А",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests answer 2</p>",
                    "letter": "Б",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests answer 3</p>",
                    "letter": "В",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests answer 4</p>",
                    "letter": "Г",
                    "correct": 1
                },
                {
                    "title": "<p>Autotests answer 5</p>",
                    "letter": "Д",
                    "correct": 1
                }
            ],
            "questionAnswers": [[0], [1], [2], [3], [4]],
            "mediaLinks": [],
            "subQuestions": {},
            "validationMessage": ""
        }
        response = human_api.patch(
            path=path,
            cookies={"authToken": token},
            json=payload
        )

        return response

    @staticmethod
    @allure.step("Створення питання типу Відкрите")
    def add_opened_question(path: str, token: str) -> Response:
        payload = {
            "title": "<p>Autotests opened question</p>",
            "type": 6,
            "score": 1,
            "answers": [{"title": ""},
                        {"title": ""},
                        {"title": ""},
                        {"title": ""},
                        {"title": ""}],
            "questionAnswers": [],
            "scoringMode": 1,
            "subQuestions": [],
            "quiz_id": os.getenv('HUM_NEW_LESSON_QUIZ_CONTENT_ID')
        }

        response = human_api.post(
            path=path,
            cookies={"authToken": token},
            json=payload
        )

        return response

    @staticmethod
    @allure.step("Створення питання типу Відкрите")
    def update_opened_question(path: str, token: str, title: str) -> Response:
        title_value = ""
        if title == 1:
            title_value = "<p>Autotests opened question edited</p>"
        if title == 2:
            title_value = "<p>Autotests opened question edited after publication</p>"

        payload = {
            "title": f"{title_value}",
            "type": 6,
            "score": 1,
            "answers": [{"title": ""},
                        {"title": ""},
                        {"title": ""},
                        {"title": ""},
                        {"title": ""}],
            "questionAnswers": [],
            "scoringMode": 1,
            "subQuestions": [],
            "quiz_id": os.getenv('HUM_NEW_LESSON_QUIZ_CONTENT_ID')
        }

        response = human_api.patch(
            path=path,
            cookies={"authToken": token},
            json=payload
        )

        return response

    @staticmethod
    @allure.step("Публікація тесту")
    def publish_lesson_quiz(path: str, token: str) -> Response:
        payload = {
            "id": os.getenv('HUM_NEW_LESSON_QUIZ_ID'),
        }

        response = human_api.post(
            path=path,
            cookies={"authToken": token},
            json=payload
        )

        return response
