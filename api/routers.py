from fastapi import APIRouter

from api.dependencies import ServiceDep
from api.schemas import (
    EnterScoreRequestSchema,
    EnterScoreResponseSchema,
    RegisterUserRequestSchema,
    RegisterUserResponseSchema,
    SubjectsResponseSchema,
    ViewScoresResponseSchema,
)

router = APIRouter(prefix="/api/v1")


@router.post("/register", response_model=RegisterUserResponseSchema, status_code=201)
async def register_user(data: RegisterUserRequestSchema, service: ServiceDep) -> RegisterUserResponseSchema:
    return await service.register_user(data)


@router.post("/enter_score", response_model=EnterScoreResponseSchema, status_code=201)
async def enter_score(data: EnterScoreRequestSchema, service: ServiceDep) -> EnterScoreResponseSchema:
    return await service.add_user_subject_score(data)


@router.get("/view_scores", response_model=ViewScoresResponseSchema, status_code=200)
async def view_scores(tg_user_id: int, service: ServiceDep) -> ViewScoresResponseSchema:
    return await service.view_subjects_scores(tg_user_id)


@router.get("/get_subjects", response_model=SubjectsResponseSchema, status_code=200)
async def get_subjects(service: ServiceDep) -> SubjectsResponseSchema:
    return await service.get_all_subjects()
