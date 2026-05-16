from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, RootModel, Field


class PhoneNumber(RootModel[str]):
    root: str = Field(pattern=r"^\+[1-9][0-9]{4,14}$")


### SIM SWAP ###
class CreateCheckSimSwap(BaseModel):
    phoneNumber: PhoneNumber
    maxAge: int


class CheckSimSwapInfo(BaseModel):
    swapped: bool


class CreateSimSwapDate(BaseModel):
    phoneNumber: PhoneNumber


class SimSwapInfo(BaseModel):
    latestSimChange: str | None


### DEVICE SWAP ###
class DeviceSwapInfo(BaseModel):
    latestDeviceChange: datetime | None
    monitoredPeriod: int


class CreateDeviceSwapDate(BaseModel):
    phoneNumber: PhoneNumber


class CreateCheckDeviceSwap(BaseModel):
    maxAge: int
    phoneNumber: PhoneNumber


class CheckDeviceSwapInfo(BaseModel):
    swapped: bool


### LOCATION ###
class AreaType(str, Enum):
    CIRCLE = "CIRCLE"
    POLYGON = "POLYGON"


class Area(BaseModel):
    areaType: AreaType


class Point(BaseModel):
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)


class Circle(BaseModel):
    areaType: AreaType = AreaType.CIRCLE
    center: Point
    radius: float = Field(ge=1)


class Polygon(BaseModel):
    areaType: AreaType = AreaType.POLYGON
    boundary: list[Point]


class Location(BaseModel):
    area: Circle | Polygon
    lastLocationTime: str | datetime


class DeviceIPv4Addr(BaseModel):
    privateAddress: str
    publicAddress: str
    publicPort: Optional[int] = Field(ge=0, le=65535, default=None)


class Device(BaseModel):
    ipv4Address: Optional[DeviceIPv4Addr] = Field(default=None)
    ipv6Address: Optional[str] = Field(default=None)
    phoneNumber: Optional[PhoneNumber] = Field(default=None)


class RetrievalLocationRequest(BaseModel):
    device: Device
    maxAge: Optional[int] = Field(default=None)


class OrangeErrorInfo(BaseModel):
    code: str
    message: str
    status: int
