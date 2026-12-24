from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db
from app.services import generate_sensor_value, process_measurement

router = APIRouter(prefix="/sensors", tags=["Sensors"])


@router.post("/", response_model=schemas.SensorResponse)
def create_sensor(sensor: schemas.SensorCreate, db: Session = Depends(get_db)):
    # Проверка существования оборудования
    equipment = (
        db.query(models.Equipment)
        .filter(models.Equipment.id == sensor.equipment_id)
        .first()
    )

    if equipment is None:
        raise HTTPException(status_code=404, detail="Оборудование не найдено")

    # Проверка допустимого диапазона
    if sensor.min_value >= sensor.max_value:
        raise HTTPException(
            status_code=400,
            detail="Минимальное значение должно быть меньше максимального",
        )

    new_sensor = models.Sensor(**sensor.model_dump())

    db.add(new_sensor)
    db.commit()
    db.refresh(new_sensor)

    return new_sensor


@router.get("/", response_model=list[schemas.SensorResponse])
def get_sensors(db: Session = Depends(get_db)):
    return db.query(models.Sensor).all()


@router.get("/{sensor_id}", response_model=schemas.SensorResponse)
def get_sensor(sensor_id: int, db: Session = Depends(get_db)):
    sensor = db.query(models.Sensor).filter(models.Sensor.id == sensor_id).first()

    if sensor is None:
        raise HTTPException(status_code=404, detail="Датчик не найден")

    return sensor


@router.post("/{sensor_id}/simulate", response_model=schemas.MeasurementResult)
def simulate_sensor(sensor_id: int, db: Session = Depends(get_db)):
    sensor = db.query(models.Sensor).filter(models.Sensor.id == sensor_id).first()

    if sensor is None:
        raise HTTPException(status_code=404, detail="Датчик не найден")

    # Генерация случайного показания
    value = generate_sensor_value(sensor)

    # Обработка полученного значения
    result = process_measurement(db, sensor_id, value)

    return result
