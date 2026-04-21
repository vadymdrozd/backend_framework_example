import os

from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass(init=False, frozen=True)
class ParentEndpointsCollection:
    parent_in_student: str = f"/user/parent-in-student/{os.getenv('HUM_PUPIL_ID')}"
    analytics_lessons_comments: str = f"/{os.getenv('HUM_PUPIL_ID')}/analytics/common/rating-comments/student/{os.getenv('HUM_PUPIL_ID')}"
    analytics_daily_comments: str = f"/{os.getenv('HUM_PUPIL_ID')}/analytics/daily-comments"
    analytics_weekly_comments: str = f"/{os.getenv('HUM_PUPIL_ID')}/analytics/weekly-comments"
    analytics_courses_comments: str = f"/{os.getenv('HUM_PUPIL_ID')}/analytics/courses-comments"
