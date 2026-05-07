# main.py
from fastapi import FastAPI
from app.api.devices import router as devices_router
from app.services.device_service import monitor_devices
import asyncio

app = FastAPI(title="Network Monitoring API")

app.include_router(devices_router)

@app.on_event("startup")
async def startup_event():
    # Start background monitoring task
    asyncio.create_task(monitor_devices())

# Simple health endpoint for Prometheus scrape
@app.get("/health")
async def health():
    return {"status": "ok"}
