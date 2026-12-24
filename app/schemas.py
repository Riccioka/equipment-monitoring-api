from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


# Схемы оборудования
class EquipmentCreate(BaseModel):
    name: str
    type: str
    location: str


class EquipmentResponse(EquipmentCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)


# Схемы датчиков
class SensorCreate(BaseModel):
    equipment_id: int
    name: str
    sensor_type: str
    unit: str
    min_value: float
    max_value: float


class SensorResponse(SensorCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)


# Схемы измерений
class MeasurementCreate(BaseModel):
    sensor_id: int
    value: float


class MeasurementResponse(BaseModel):
    id: int
    sensor_id: int
    value: float
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)


class MeasurementResult(MeasurementResponse):
    status: str
    message: Optional[str] = None


# Схемы предупреждений
class AlertResponse(BaseModel):
    id: int
    sensor_id: int
    measurement_id: int
    message: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
