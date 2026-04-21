from dataclasses import dataclass

from core.config.user_config import UserConfig
from core.config.endpoints_collection import EndpointsCollection
from core.config.methods_colection import MethodsCollection
from core.config.db.db_methods import DBMethods
from core.singleton import Singleton


@dataclass(init=False, frozen=True)
class Config(Singleton):
    user: UserConfig = UserConfig()
    endpoint: EndpointsCollection = EndpointsCollection()
    method: MethodsCollection = MethodsCollection()
    db: DBMethods = DBMethods()
