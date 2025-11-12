import pytest


class TestAPI:
    @pytest.mark.asyncio 
    async def test_register_user_success(self, client):  
        response = await client.post("/api/v1/register", json={ 
            "tg_user_id": 123,
            "first_name": "John", 
            "last_name": "Doe"
        })
        
        assert response.status_code == 201
        data = response.json()
        assert data["tg_user_id"] == 123
        assert data["first_name"] == "John"
    
    @pytest.mark.asyncio  
    async def test_register_duplicate_user(self, client):  
        await client.post("/api/v1/register", json={  
            "tg_user_id": 123,
            "first_name": "John", 
            "last_name": "Doe"
        })
        
        response = await client.post("/api/v1/register", json={  
            "tg_user_id": 123,
            "first_name": "Jane", 
            "last_name": "Smith"
        })
        
        assert response.status_code == 409
    
    @pytest.mark.asyncio  
    async def test_enter_score_success(self, client, test_data):  
        await client.post("/api/v1/register", json={  
            "tg_user_id": 123,
            "first_name": "John", 
            "last_name": "Doe"
        })
        
        response = await client.post("/api/v1/enter_score", json={  
            "tg_user_id": 123,
            "subject_name": "Математика",
            "score": 85
        })
        
        assert response.status_code == 201
        data = response.json()
        assert data["score"] == 85
    
    @pytest.mark.asyncio  
    async def test_enter_score_user_not_found(self, client):  
        response = await client.post("/api/v1/enter_score", json={  
            "tg_user_id": 999,
            "subject_name": "Математика", 
            "score": 85
        })
        
        assert response.status_code == 404
    
    @pytest.mark.asyncio  
    async def test_view_scores_success(self, client, test_data):  
        await client.post("/api/v1/register", json={  
            "tg_user_id": 123,
            "first_name": "John", 
            "last_name": "Doe"
        })
        
        await client.post("/api/v1/enter_score", json={  
            "tg_user_id": 123,
            "subject_name": "Математика",
            "score": 85
        })
        
        response = await client.get("/api/v1/view_scores", params={"tg_user_id": 123})  
        
        assert response.status_code == 200
        data = response.json()
        assert len(data["scores"]) == 1
        assert data["scores"][0]["name"] == "Математика"
        assert data["scores"][0]["score"] == 85
    
    @pytest.mark.asyncio  
    async def test_view_scores_user_not_found(self, client):  
        response = await client.get("/api/v1/view_scores", params={"tg_user_id": 999})  
        
        assert response.status_code == 404
    
    @pytest.mark.asyncio  
    async def test_get_subjects(self, client, test_data):  
        response = await client.get("/api/v1/get_subjects")  
        
        assert response.status_code == 200
        data = response.json()
        assert len(data["subjects"]) == 3