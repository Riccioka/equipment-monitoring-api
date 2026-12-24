from datetime import datetime

from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, String

from app.database import Base


# Таблица оборудования
class Equipment(Base):
    __tablename__ = "equipment"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    type = Column(String, nullable=False)
    location = Column(String, nullable=False)


# Таблица датчиков
class Sensor(Base):
    __tablename__ = "sensors"

    id = Column(Integer, primary_key=True, index=True)

    equipment_id = Column(Integer, ForeignKey("equipment.id"), nullable=False)

    name = Column(String, nullable=False)
    sensor_type = Column(String, nullable=False)
    unit = Column(String, nullable=False)

    min_value = Column(Float, nullable=False)
    max_value = Column(Float, nullable=False)


# Таблица измерений
class Measurement(Base):
    __tablename__ = "measurements"

    id = Column(Integer, primary_key=True, index=True)

    sensor_id = Column(Integer, ForeignKey("sensors.id"), nullable=False)

    value = Column(Float, nullable=False)

    timestamp = Column(DateTime, default=datetime.utcnow)


# Таблица предупреждений
class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)

    sensor_id = Column(Integer, ForeignKey("sensors.id"), nullable=False)

    measurement_id = Column(Integer, ForeignKey("measurements.id"), nullable=False)

    message = Column(String, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)
