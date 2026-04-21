import pytest
from httpx import AsyncClient, ASGITransport
from src.main import app


@pytest.mark.asyncio
async def test_validate_api_key_invalid():
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        async with app.router.lifespan_context(app):
            response = await client.get(
                "/auth/validate-api-key",
                headers={"x-api-key": "invalid_key"},
            )

    assert response.status_code == 403


@pytest.mark.asyncio
async def test_validate_api_key_missing_header() -> None:
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        response = await client.get("/auth/validate-api-key")

    assert response.status_code == 422
