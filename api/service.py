import logging

from fastapi import HTTPException
from sqlalchemy.exc import DBAPIError, IntegrityError

from api.repo import Repo
from api.schemas import (
    EnterScoreRequestSchema,
    EnterScoreResponseSchema,
    RegisterUserRequestSchema,
    RegisterUserResponseSchema,
    SubjectResponseSchema,
    SubjectsResponseSchema,
    UserSubjectResponseSchema,
    ViewScoresResponseSchema,
)

logger = logging.getLogger(__name__)


class Service:
    def __init__(self, repo: Repo) -> None:
        self._repo = repo

    async def register_user(self, data: RegisterUserRequestSchema) -> RegisterUserResponseSchema:
        data_dict = data.model_dump()

        try:
            user = await self._repo.add_user(data_dict)
            return RegisterUserResponseSchema.model_validate(user, from_attributes=True)
        except IntegrityError as e:
            logger.error(e)
            raise HTTPException(
                status_code=409,
                detail="User with this tg_user_id already exists",
            )

    async def add_user_subject_score(self, data: EnterScoreRequestSchema) -> EnterScoreResponseSchema:
        data_dict = data.model_dump()

        try:
            user = await self._repo.get_user_by_tg_user_id(data_dict["tg_user_id"])
        except DBAPIError as e:
            logger.error(e)
            raise HTTPException(
                status_code=400,
                detail="Bad request",
            )

        if not user:
            raise HTTPException(
                status_code=404,
                detail="User not found",
            )

        subject = await self._repo.get_subject_by_name(data_dict["subject_name"])
        if not subject:
            raise HTTPException(
                status_code=404,
                detail="Subject not found",
            )

        try:
            user_subject = await self._repo.add_user_subject_score(user.id, subject.id, data_dict["score"])
            return EnterScoreResponseSchema.model_validate(user_subject, from_attributes=True)
        except IntegrityError as e:
            logger.error(e)
            raise HTTPException(
                status_code=409,
                detail="User already has score for this subject",
            )

    async def view_subjects_scores(self, tg_user_id: int) -> ViewScoresResponseSchema:
        try:
            user = await self._repo.get_user_by_tg_user_id(tg_user_id)
        except DBAPIError as e:
            logger.error(e)
            raise HTTPException(
                status_code=400,
                detail="Bad request",
            )

        if not user:
            raise HTTPException(
                status_code=404,
                detail="User not found",
            )
        scores = await self._repo.get_user_subjects_scores(user.id)

        return ViewScoresResponseSchema(
            scores=[UserSubjectResponseSchema(name=score.subject.name, score=score.score) for score in scores]
        )

    async def get_all_subjects(self) -> SubjectsResponseSchema:
        subjects = await self._repo.get_all_subjects()
        return SubjectsResponseSchema(
            subjects=[SubjectResponseSchema.model_validate(subject, from_attributes=True) for subject in subjects]
        )
