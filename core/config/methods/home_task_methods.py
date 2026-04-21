import requests
import json
import os

from typing import List
from dotenv import load_dotenv

load_dotenv()


class HomeTaskMethods:

    @staticmethod
    def get_home_tasks_ids(lesson_url, token) -> List:
        """
        Method for getting home task ids from lesson
        :param lesson_url: a lesson endpoint
        :param token: a user cookie token
        :return: an array with the lesson tasks ids
        """
        response = requests.get(
            url=f"{os.getenv('HUM_BASE_URL')}{lesson_url}",
            cookies={"authToken": token}
        )

        lesson_dict = json.loads(response.content)

        tasks_ids_array = []

        for task in range(len(lesson_dict["home_tasks"])):
            tasks_ids_array.append(lesson_dict["home_tasks"][task]["id"])

        return tasks_ids_array
