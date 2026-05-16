# main.py

from typing import Any

import uvicorn
from fastapi import FastAPI, Request
from src.bootstrap.lifespan import lifespan
from src.api.routes import auth

from src.adapters.orange import OrangeCamaraAdapter

app: FastAPI = FastAPI(lifespan=lifespan)
app.include_router(auth.router)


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


@app.get("/ds-check")
async def ds_check() -> dict[str, Any]:
    adapter = await OrangeCamaraAdapter.create()
    res = await adapter.device_swap.check("+99012345678", 240)
    return {"swapped": res}


@app.get("/ds-retrieve")
async def ds_retrieve() -> dict[str, Any]:
    adapter = await OrangeCamaraAdapter.create()
    res = await adapter.device_swap.retrieve_date("+99012345678")
    return {"lastSwap": res.latestDeviceChange, "window": res.monitoredPeriod}


@app.get("/ss-check")
async def ss_check() -> dict[str, Any]:
    adapter = await OrangeCamaraAdapter.create()
    res = await adapter.sim_swap.check("+99012345678", max_age=240)
    return {"swapped": res}


@app.get("/ss-retrieve")
async def ss_retrieve() -> dict[str, Any]:
    adapter = await OrangeCamaraAdapter.create()
    res = await adapter.sim_swap.retrieve_date("+99012345678")
    return {"lastSwap": res}


@app.get("/lr-retrieve")
async def lr_retrieve() -> dict[str, Any]:
    adapter = app.state.orchestrator.feature.engine.orange
    res = await adapter.location_retrieval.retrieve_location_by_number("+99012345678")
    if res is None:
        return {"error": "error"}

    return res.model_dump()


if __name__ == "__main__":
    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)
