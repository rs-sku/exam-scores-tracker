import pytest
from unittest.mock import AsyncMock, MagicMock


@pytest.fixture
def mock_message():
    message = MagicMock()
    message.from_user.id = 123
    message.text = ""
    message.answer = AsyncMock()
    return message


@pytest.fixture
def mock_callback():
    callback = MagicMock()
    callback.from_user.id = 123
    callback.data = ""
    callback.message.answer = AsyncMock()
    callback.answer = AsyncMock()
    return callback


@pytest.fixture
def mock_state():
    state = MagicMock()
    state.set_state = AsyncMock()
    state.clear = AsyncMock()
    state.get_data = AsyncMock(return_value={})
    state.update_data = AsyncMock()
    return state


@pytest.fixture
def mock_service():
    service = MagicMock()
    service.register = AsyncMock()
    service.enter_score = AsyncMock()
    service.get_scores = AsyncMock()
    service.get_subjects = AsyncMock()
    return service