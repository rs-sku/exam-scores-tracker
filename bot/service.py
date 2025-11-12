import logging

import aiohttp

from bot.constants import TextAnswers
from bot.settings import Settings

logger = logging.getLogger(__name__)


class Service:
    def __init__(self, session: aiohttp.ClientSession, settings: Settings) -> None:
        self._session = session
        self._settings = settings

    async def register(self, tg_user_id: int, first_name: str, last_name: str) -> str:
        jsn = {"tg_user_id": tg_user_id, "first_name": first_name, "last_name": last_name}

        async with self._session.post(f"{self._settings.API_BASE_URL}/register", json=jsn) as response:
            status_code = response.status
            logger.info(f"Register {status_code=}")

        if status_code == 201:
            return TextAnswers.SUCCESS_REGISTER.value
        elif status_code == 409:
            return TextAnswers.ALREADY_REGISTERED.value
        elif status_code == 422:
            return TextAnswers.BAD_INPUT.value
        else:
            logger.error(f"Register {status_code=}")
            return TextAnswers.UNAVAILABLE.value

    async def enter_score(self, tg_user_id: int, subject_name: str, score: int) -> str:
        jsn = {"tg_user_id": tg_user_id, "subject_name": subject_name, "score": score}

        async with self._session.post(f"{self._settings.API_BASE_URL}/enter_score", json=jsn) as response:
            status_code = response.status
            logger.info(f"Enter score {status_code=}")

        if status_code == 201:
            return TextAnswers.MARK_ADDED.value
        elif status_code == 404:
            return TextAnswers.NEED_TO_REGISTER.value
        elif status_code == 409:
            return TextAnswers.ALREADY_HAS_MARK.value
        elif status_code == 422:
            return TextAnswers.BAD_INPUT.value
        else:
            logger.error(f"Enter score {status_code=}")
            return TextAnswers.UNAVAILABLE.value

    async def get_scores(self, tg_user_id: int) -> str:
        async with self._session.get(
            f"{self._settings.API_BASE_URL}/view_scores", params={"tg_user_id": tg_user_id}
        ) as response:
            status_code = response.status
            logger.info(f"Get scores {status_code=}")

            if status_code == 404:
                return TextAnswers.NEED_TO_REGISTER.value

            if status_code != 200:
                return TextAnswers.UNAVAILABLE.value

            try:
                resp_json = await response.json()
                scores = resp_json["scores"]
                if not scores:
                    return TextAnswers.NO_SCORES.value

                res = "Ваши оценки:\n\n"
                for subject_data in scores:
                    res += f"{subject_data['name']}: {subject_data['score']}\n"
                return res[:-1]

            except Exception as e:
                logger.error(e)
                return TextAnswers.UNAVAILABLE.value

    async def get_subjects(self) -> list[str]:
        async with self._session.get(f"{self._settings.API_BASE_URL}/get_subjects") as response:
            status_code = response.status
            logger.info(f"Get subjects {status_code=}")

            if status_code != 200:
                return []

            try:
                resp_json = await response.json()
                return [subject["name"] for subject in resp_json["subjects"]]

            except Exception as e:
                logger.error(e)
                return []
