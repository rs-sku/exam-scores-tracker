import pytest
from sqlalchemy.exc import IntegrityError



class TestRepo:
    @pytest.mark.asyncio
    async def test_add_user(self, test_repo, test_session):
        user_data = {"tg_user_id": 123, "first_name": "John", "last_name": "Doe"}
        user = await test_repo.add_user(user_data)
        
        assert user.id is not None
        assert user.tg_user_id == 123
        assert user.first_name == "John"
    
    @pytest.mark.asyncio 
    async def test_add_duplicate_user(self, test_repo):
        user_data = {"tg_user_id": 123, "first_name": "John", "last_name": "Doe"}
        await test_repo.add_user(user_data)
        
        with pytest.raises(IntegrityError):
            await test_repo.add_user(user_data)
    
    @pytest.mark.asyncio
    async def test_get_user_by_tg_id(self, test_repo):
        user_data = {"tg_user_id": 123, "first_name": "John", "last_name": "Doe"}
        await test_repo.add_user(user_data)
        
        user = await test_repo.get_user_by_tg_user_id(123)
        assert user is not None
        assert user.tg_user_id == 123
        
        user = await test_repo.get_user_by_tg_user_id(999)
        assert user is None
    
    @pytest.mark.asyncio
    async def test_add_user_subject_score(self, test_repo, test_data):
        user = await test_repo.add_user({"tg_user_id": 123, "first_name": "John", "last_name": "Doe"})
        subject = test_data["subjects"][0]
        
        user_subject = await test_repo.add_user_subject_score(user.id, subject.id, 85)
        
        assert user_subject.user_id == user.id
        assert user_subject.subject_id == subject.id
        assert user_subject.score == 85
    
    @pytest.mark.asyncio
    async def test_get_user_subjects_scores(self, test_repo, test_data):
        user = await test_repo.add_user({"tg_user_id": 123, "first_name": "John", "last_name": "Doe"})
        subject = test_data["subjects"][0]
        
        await test_repo.add_user_subject_score(user.id, subject.id, 85)
        scores = await test_repo.get_user_subjects_scores(user.id)
        
        assert len(scores) == 1
        assert scores[0].score == 85
        assert scores[0].subject.name == "Математика"