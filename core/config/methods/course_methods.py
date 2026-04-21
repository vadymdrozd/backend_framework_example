import requests
import json
import os

from typing import List

from dotenv import load_dotenv

load_dotenv()


class CourseMethods:

    @staticmethod
    def get_course_pupils(course_url, token) -> List:
        """
        Method for getting course pupils from course
        :param course_url: a course endpoint with expand members
        :param token: a user cookie token
        :return: an array with the course pupils
        """
        response = requests.get(
            url=f"{os.getenv('HUM_BASE_URL')}{course_url}",
            cookies={"authToken": token}
        )

        course_members = json.loads(response.content)

        course_pupils = []

        for member in course_members["members"]:
            if member["group_role_id"] == 5:
                course_pupils.append(member["user_id"])

        return course_pupils
