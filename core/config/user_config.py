import os

from dotenv import load_dotenv
from dataclasses import dataclass
from core.singleton import Singleton

load_dotenv()


@dataclass(init=False, frozen=True)
class UserConfig(Singleton):
    admin = os.getenv('HUM_ADMIN')
    admin_pass = os.getenv('HUM_ADMIN_PASS')
    teacher = os.getenv('HUM_TEACHER')
    teacher_pass = os.getenv('HUM_TEACHER_PASS')
    pupil = os.getenv('HUM_PUPIL')
    pupil_pass = os.getenv('HUM_PUPIL_PASS')
    parent = os.getenv('HUM_PARENT')
    parent_pass = os.getenv('HUM_PARENT_PASS')
