import pytest 
from httpx import AsyncClient
from src.main import app

@pytest.mark.asyncio
async def test_validate_api_key_invalid() -> None:
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get(
            "/validate-api-key",
            headers={"x-api-key": "invalid_key"},
        )
    assert response.status_code == 403

@pytest.mark.asyncio
async def test_validate_api_key_missing_header() -> None:
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/validate-api-key")
    assert response.status_code == 422