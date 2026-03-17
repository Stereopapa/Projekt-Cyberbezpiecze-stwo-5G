# main.py

from typing import Any
from fastapi import FastAPI, Request
from app.adapters.orange_auth_adapter import orange_auth_adapter
from app.adapters.orange_camara_adapter import orange_camara_adapter

app: FastAPI = FastAPI()


@app.get("/alive")
async def health() -> dict[str, str]:
    return {"message": "Server alive"}


@app.get("/auth")
async def auth() -> dict[str, str]:
    user_token = await orange_auth_adapter.get_user_token()
    admin_token = await orange_auth_adapter.get_admin_token()
    return {"user_token": user_token, "admin_token": admin_token}


@app.get("/check")
async def check() -> str:
    swapped = await orange_camara_adapter.check_phone_sim_swap(
        "+99012345678", 240
    )
    return "true" if swapped else "false"


@app.post("/echo")
async def echo(request: Request, payload: dict[str, Any]) -> dict[str, Any]:
    client_ip: str = request.client.host if request.client else "Unknown ip"
    client_port: int = request.client.port if request.client else 0
    user_agent: str | None = request.headers.get("user-agent")

    return {
        "client_info": {
            "ip": client_ip,
            "port": client_port,
            "user_agent": user_agent,
        },
        "received_body": payload,
    }
