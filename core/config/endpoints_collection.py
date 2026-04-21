import os

from dataclasses import dataclass
from dotenv import load_dotenv
from core.config.endpoints.teacher_endpoints_collection import TeacherEndpointsCollection
from core.config.endpoints.admin_endpoints_collection import AdminEndpointsCollection
from core.config.endpoints.pupil_endpoints_collection import PupilEndpointsCollection
from core.config.endpoints.parent_endpoints_collection import ParentEndpointsCollection
from core.config.endpoints.superadmin_endpoints_collection import SuperAdminEndpointsCollection

load_dotenv()


@dataclass(init=False, frozen=True)
class EndpointsCollection:
    auth: str = f"{os.getenv('HUM_BASE_URL')}/auth"
    logout: str = f"{os.getenv('HUM_BASE_URL')}/auth/logout"
    registration: str = f"/user"
    email_verification: str = f"/user/email-verification"
    password_recovery: str = f"/user/request-reset-password"
    delete_account: str = f"/user/"
    delete_account_by_token: str = f"/user/delete-account-by-token"
    teacher: TeacherEndpointsCollection = TeacherEndpointsCollection()
    admin: AdminEndpointsCollection = AdminEndpointsCollection()
    pupil: PupilEndpointsCollection = PupilEndpointsCollection()
    parent: ParentEndpointsCollection = ParentEndpointsCollection()
    superadmin: SuperAdminEndpointsCollection = SuperAdminEndpointsCollection()
