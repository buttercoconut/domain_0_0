# services/device_service.py
from typing import List
from app.models.device import Device, DeviceCreate, DeviceUpdate
from app.config import settings
import asyncpg
import asyncio

# Simple in-memory store for demo; replace with DB in production
_devices: List[Device] = []

async def init_db():
    # Placeholder for DB init
    pass

async def add_device(device_in: DeviceCreate) -> Device:
    new_id = len(_devices) + 1
    device = Device(id=new_id, **device_in.dict())
    _devices.append(device)
    return device

async def get_devices() -> List[Device]:
    return _devices

async def check_device_status(device: Device) -> dict:
    """Simulate SNMP polling and return status metrics."""
    # In real implementation, use pysnmp to fetch OIDs
    status = {
        "cpu": 20 + device.id % 10,  # dummy values
        "memory": 50 + device.id % 20,
        "interfaces": [
            {"name": "eth0", "status": "up", "speed": "1Gbps"},
            {"name": "eth1", "status": "down", "speed": "1Gbps"},
        ],
    }
    return status

async def detect_anomalies(status: dict) -> List[str]:
    alerts = []
    if status["cpu"] > 80:
        alerts.append("High CPU usage")
    if status["memory"] > 90:
        alerts.append("High Memory usage")
    return alerts

# Kafka producer placeholder
async def publish_alert(device_id: int, alert: str):
    # In real code, produce to Kafka topic
    print(f"[Kafka] Device {device_id} alert: {alert}")

async def monitor_devices():
    while True:
        for device in _devices:
            status = await check_device_status(device)
            alerts = await detect_anomalies(status)
            for alert in alerts:
                await publish_alert(device.id, alert)
        await asyncio.sleep(60)  # poll every minute
