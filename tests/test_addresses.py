# tests/test_addresses.py
import pytest
from httpx import AsyncClient
from app.main import create_app
from app.db import init_db
import os
from sqlmodel import create_engine, SQLModel


@pytest.fixture(autouse=True)
def prepare_db(tmp_path, monkeypatch):
    """
    Use a temporary sqlite file for tests so tests are isolated.
    """
    db_file = tmp_path / "test_addresses.db"
    url = f"sqlite:///{db_file}"
    monkeypatch.setenv("DATABASE_URL", url)
    # re-import settings by creating app which reads env .env via pydantic BaseSettings
    app = create_app()
    init_db()
    yield
    # cleanup done by tmp_path


@pytest.mark.asyncio
async def test_create_and_near():
    app = create_app()
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # create one address at approximate coordinates (0,0)
        payload = {"name": "Origin", "latitude": 0.0, "longitude": 0.0}
        r = await ac.post("/addresses/", json=payload)
        assert r.status_code == 201
        data = r.json()
        assert data["name"] == "Origin"

        # query near with small radius
        r2 = await ac.get(
            "/addresses/near", params={"lat": 0.0, "lon": 0.0, "radius_km": 1.0}
        )
        assert r2.status_code == 200
        arr = r2.json()
        assert any(a["name"] == "Origin" for a in arr)
