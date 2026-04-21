import pytest
import os

from core.config.config import Config
from utils.api_client import ApiClient
from dotenv import load_dotenv

load_dotenv()


@pytest.fixture(scope="session")
def config():
    yield Config()


@pytest.fixture(scope="session")
def human_api():
    return ApiClient(base_url=os.getenv("HUM_BASE_URL"))


@pytest.fixture(scope="session")
def human_files_api():
    return ApiClient(base_url=os.getenv("HUM_FILES_URL"))
