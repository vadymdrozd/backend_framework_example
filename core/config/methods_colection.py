from dataclasses import dataclass
from dotenv import load_dotenv
from core.config.methods.quiz_methods import QuizMethods
from core.config.methods.home_task_methods import HomeTaskMethods
from core.config.methods.course_methods import CourseMethods


load_dotenv()


@dataclass(init=False, frozen=True)
class MethodsCollection:
    quiz_methods = QuizMethods()
    home_task_methods = HomeTaskMethods()
    course_methods = CourseMethods()
