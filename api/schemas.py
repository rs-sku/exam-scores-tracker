from pydantic import BaseModel, field_validator


class RegisterUserRequestSchema(BaseModel):
    tg_user_id: int
    first_name: str
    last_name: str


class RegisterUserResponseSchema(RegisterUserRequestSchema):
    id: int


class EnterScoreRequestSchema(BaseModel):
    tg_user_id: int
    subject_name: str
    score: int

    @field_validator("score")
    def validate_score(cls, score: int) -> int:
        if score < 0 or score > 100:
            raise ValueError("score must be between 0 and 100")
        return score


class EnterScoreResponseSchema(BaseModel):
    user_id: int
    subject_id: int
    score: int


class UserSubjectResponseSchema(BaseModel):
    name: str
    score: int


class ViewScoresResponseSchema(BaseModel):
    scores: list[UserSubjectResponseSchema]


class SubjectResponseSchema(BaseModel):
    id: int
    name: str


class SubjectsResponseSchema(BaseModel):
    subjects: list[SubjectResponseSchema]
