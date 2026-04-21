import os

from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass(init=False, frozen=True)
class PupilEndpointsCollection:
    global_feed: str = f"/{os.getenv('HUM_PUPIL_ID')}/feed/post/global"
    calendar: str = f"/{os.getenv('HUM_PUPIL_ID')}/calendar?dateStart=1714942800&dateFinish=1715547600"
    my_courses: str = f"/{os.getenv('HUM_PUPIL_ID')}/group/courses/my-courses"
    facultatyvy: str = f"/{os.getenv('HUM_PUPIL_ID')}/group/group?academic_year_id={os.getenv('HUM_ACADEMIC_YEAR_ID')}&type_id=6"
    gurtky: str = f"/{os.getenv('HUM_PUPIL_ID')}/group/group?academic_year_id={os.getenv('HUM_ACADEMIC_YEAR_ID')}&type_id=7"
    gpd: str = f"/{os.getenv('HUM_PUPIL_ID')}/group/group?academic_year_id={os.getenv('HUM_ACADEMIC_YEAR_ID')}&type_id=9"
    individualni: str = f"/{os.getenv('HUM_PUPIL_ID')}/group/group?academic_year_id={os.getenv('HUM_ACADEMIC_YEAR_ID')}&type_id=10"
    my_class: str = f"/{os.getenv('HUM_PUPIL_ID')}/group/group?academic_year_id={os.getenv('HUM_ACADEMIC_YEAR_ID')}&type_id=1"
    spilnoty: str = f"/{os.getenv('HUM_PUPIL_ID')}/group/community-search"
    students_tasks: str = f"/{os.getenv('HUM_PUPIL_ID')}/home-task/home-task/students-tasks"
    analytics_grades_current_average: str = f"/{os.getenv('HUM_PUPIL_ID')}/analytics/assessments/average"
    analytics_grades_current_performance: str = f"/{os.getenv('HUM_PUPIL_ID')}/analytics/assessments/performance"
    analytics_grades_current_assessments: str = f"/{os.getenv('HUM_PUPIL_ID')}/analytics/assessments"
    analytics_grades_current_average_dynamics: str = f"/{os.getenv('HUM_PUPIL_ID')}/analytics/assessments/average-dynamic"
    analytics_grades_final_common: str = f"/{os.getenv('HUM_PUPIL_ID')}/analytics/common"
    analytics_comments: str = f"/{os.getenv('HUM_PUPIL_ID')}/analytics/common"
    analytics_attendance_themes: str = f"/{os.getenv('HUM_PUPIL_ID')}/analytics/attendances/themes-attendance"
    analytics_attendance_performance_dynamic_0: str = f"/{os.getenv('HUM_PUPIL_ID')}/analytics/attendances/performance-dynamic?expand=theme,lesson_event&status=0"
    analytics_attendance_performance_dynamic_2: str = f"/{os.getenv('HUM_PUPIL_ID')}/analytics/attendances/performance-dynamic?expand=theme,lesson_event&status=2"
    analytics_feedback: str = f"/{os.getenv('HUM_TEACHER_ID')}/analytics/reflections/institution?institution_id={os.getenv('HUM_INSTITUTION_ID')}"
    analytics_activity_flow_chart: str = f"/{os.getenv('HUM_PUPIL_ID')}/analytics/students-activity-history"
    analytics_activity_comparison: str = f"/{os.getenv('HUM_PUPIL_ID')}/analytics/students-activity-history-count"
    report_card: str = f"/{os.getenv('HUM_PUPIL_ID')}/report-cards/student/{os.getenv('HUM_PUPIL_ID')}"
    home_task: str = f"/{os.getenv('HUM_PUPIL_ID')}/home-task/home-tasks-users/"
    submit_home_task: str = f"/{os.getenv('HUM_PUPIL_ID')}/home-task/home-tasks-users/send/"
    theme: str = f"/{os.getenv('HUM_PUPIL_ID')}/plan/theme"

