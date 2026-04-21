import pytest

from utils.auth_helper import authenticate, logout


@pytest.fixture(scope="session")
def teacher_token(config):
    response, token, elapsed_time = authenticate(config.user.teacher, config.user.teacher_pass)

    yield token

    logout(token)


@pytest.fixture(scope="session")
def admin_token(config):
    response, token, elapsed_time = authenticate(config.user.admin, config.user.admin_pass)

    yield token

    logout(token)


@pytest.fixture(scope="session")
def parent_token(config):
    response, token, elapsed_time = authenticate(config.user.parent, config.user.parent_pass)

    yield token

    logout(token)


@pytest.fixture(scope="session")
def pupil_token(config):
    response, token, elapsed_time = authenticate(config.user.pupil, config.user.pupil_pass)

    yield token

    logout(token)
