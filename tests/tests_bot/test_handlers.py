import pytest
from bot.routers import start_cmd_handler, register_cmd__handler, enter_score_cmd_handler, view_scores_cmd_handler
from bot.routers import register_state_handler, enter_score_callback_handler, enter_score_state_handler
from bot.constants import TextAnswers


class TestBotHandlers:
    @pytest.mark.asyncio
    async def test_start_command(self, mock_message, mock_state):
        await start_cmd_handler(mock_message, mock_state)
        mock_state.clear.assert_called_once()

    @pytest.mark.asyncio
    async def test_register_command(self, mock_message, mock_state):
        await register_cmd__handler(mock_message, mock_state)
        mock_state.set_state.assert_called_once()

    @pytest.mark.asyncio
    async def test_register_success(self, mock_message, mock_state, mock_service):
        mock_message.text = "Иван Петров"
        mock_service.register.return_value = TextAnswers.SUCCESS_REGISTER.value
        await register_state_handler(mock_message, mock_state, mock_service)
        mock_service.register.assert_called_with(123, "Иван", "Петров")

    @pytest.mark.asyncio
    async def test_register_bad_input(self, mock_message, mock_state, mock_service):
        mock_message.text = "Иван"
        await register_state_handler(mock_message, mock_state, mock_service)
        mock_message.answer.assert_called_with(TextAnswers.BAD_INPUT.value)

    @pytest.mark.asyncio
    async def test_enter_score_with_subjects(self, mock_message, mock_service):
        mock_service.get_subjects.return_value = ["Математика"]
        await enter_score_cmd_handler(mock_message, mock_service)
        mock_service.get_subjects.assert_called_once()

    @pytest.mark.asyncio
    async def test_enter_score_callback(self, mock_callback, mock_state):
        mock_callback.data = "sub:Математика"
        await enter_score_callback_handler(mock_callback, mock_state)
        mock_state.set_state.assert_called_once()

    @pytest.mark.asyncio
    async def test_enter_score_success(self, mock_message, mock_state, mock_service):
        mock_message.text = "85"
        mock_state.get_data.return_value = {"subject": "Математика"}
        mock_service.enter_score.return_value = TextAnswers.MARK_ADDED.value
        await enter_score_state_handler(mock_message, mock_state, mock_service)
        mock_service.enter_score.assert_called_with(123, "Математика", 85)

    @pytest.mark.asyncio
    async def test_view_scores(self, mock_message, mock_service):
        await view_scores_cmd_handler(mock_message, mock_service)
        mock_service.get_scores.assert_called_with(123)