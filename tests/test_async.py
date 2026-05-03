
import pytest
from httpx import AsyncClient
from app.main import app

@pytest.mark.anyio
async def test_async():
    async with AsyncClient(app=app, base_url="http://test") as client:
        await client.post("/products", json={"name":"Async","description":"Desc"})
        r = await client.get("/products/1")
    assert r.status_code == 200
