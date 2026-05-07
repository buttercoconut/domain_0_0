# models/device.py
from pydantic import BaseModel, Field
from typing import List, Optional

class Device(BaseModel):
    id: int
    hostname: str
    ip_address: str
    vendor: str
    model: str
    os_version: str
    location: Optional[str] = None
    tags: List[str] = []

class DeviceCreate(BaseModel):
    hostname: str
    ip_address: str
    vendor: str
    model: str
    os_version: str
    location: Optional[str] = None
    tags: List[str] = []

class DeviceUpdate(BaseModel):
    hostname: Optional[str] = None
    ip_address: Optional[str] = None
    vendor: Optional[str] = None
    model: Optional[str] = None
    os_version: Optional[str] = None
    location: Optional[str] = None
    tags: Optional[List[str]] = None
