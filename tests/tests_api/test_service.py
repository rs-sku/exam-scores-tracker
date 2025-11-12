import pytest
from fastapi import HTTPException

from api.schemas import RegisterUserRequestSchema, EnterScoreRequestSchema


class TestService:
    @pytest.mark.asyncio
    async def test_register_user_success(self, test_service, test_repo):
        data = RegisterUserRequestSchema(
            tg_user_id=123, 
            first_name="John", 
            last_name="Doe"
        )
        
        result = await test_service.register_user(data)
        
        assert result.tg_user_id == 123
        assert result.first_name == "John"
    
    @pytest.mark.asyncio
    async def test_register_duplicate_user(self, test_service):
        data = RegisterUserRequestSchema(
            tg_user_id=123, 
            first_name="John", 
            last_name="Doe"
        )
        
        await test_service.register_user(data)
        
        with pytest.raises(HTTPException) as exc_info:
            await test_service.register_user(data)
        
        assert exc_info.value.status_code == 409
    
    @pytest.mark.asyncio
    async def test_add_user_subject_score_success(self, test_service, test_data):
        user_data = RegisterUserRequestSchema(
            tg_user_id=123, first_name="John", last_name="Doe"
        )
        await test_service.register_user(user_data)
        
        score_data = EnterScoreRequestSchema(
            tg_user_id=123, subject_name="Математика", score=85
        )
        
        result = await test_service.add_user_subject_score(score_data)
        
        assert result.score == 85
    
    @pytest.mark.asyncio
    async def test_add_score_user_not_found(self, test_service, test_data):
        score_data = EnterScoreRequestSchema(
            tg_user_id=999, subject_name="Математика", score=85
        )
        
        with pytest.raises(HTTPException) as exc_info:
            await test_service.add_user_subject_score(score_data)
        
        assert exc_info.value.status_code == 404
    
    @pytest.mark.asyncio
    async def test_view_scores_empty(self, test_service):
        user_data = RegisterUserRequestSchema(
            tg_user_id=123, first_name="John", last_name="Doe"
        )
        await test_service.register_user(user_data)
        
        result = await test_service.view_subjects_scores(123)
        
        assert result.scores == []
    
    @pytest.mark.asyncio
    async def test_view_scores_with_data(self, test_service, test_data):
        user_data = RegisterUserRequestSchema(
            tg_user_id=123, first_name="John", last_name="Doe"
        )
        await test_service.register_user(user_data)
        
        score_data = EnterScoreRequestSchema(
            tg_user_id=123, subject_name="Математика", score=85
        )
        await test_service.add_user_subject_score(score_data)
        
        result = await test_service.view_subjects_scores(123)
        
        assert len(result.scores) == 1
        assert result.scores[0].name == "Математика"
        assert result.scores[0].score == 85
    
    @pytest.mark.asyncio
    async def test_get_all_subjects(self, test_service, test_data):
        result = await test_service.get_all_subjects()
        
        assert len(result.subjects) == 3
        subject_names = [s.name for s in result.subjects]
        assert "Математика" in subject_names
        assert "Русский язык" in subject_names