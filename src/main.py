# main.py

from typing import Any

import uvicorn
from fastapi import FastAPI, Request
from src.bootstrap.lifespan import lifespan
from src.api.routes import auth

app: FastAPI = FastAPI(lifespan=lifespan)
app.include_router(auth.router, prefix="/auth")


@app.get("/alive")
async def health() -> dict[str, str]:
    return {"message": "Server alive"}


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


if __name__ == "__main__":
    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)
