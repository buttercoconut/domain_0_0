# api/devices.py
from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.models.device import Device, DeviceCreate, DeviceUpdate
from app.services.device_service import add_device, get_devices, monitor_devices

router = APIRouter(prefix="/devices", tags=["devices"])

@router.post("/", response_model=Device)
async def create_device(device_in: DeviceCreate):
    return await add_device(device_in)

@router.get("/", response_model=List[Device])
async def list_devices():
    return await get_devices()

# Background task to start monitoring
# In main.py we will add this as startup event
