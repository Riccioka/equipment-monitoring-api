from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db
from app.services import process_measurement

router = APIRouter(tags=["Measurements"])


@router.post("/measurements", response_model=schemas.MeasurementResult)
def create_measurement(
    measurement: schemas.MeasurementCreate, db: Session = Depends(get_db)
):
    result = process_measurement(db, measurement.sensor_id, measurement.value)

    if result is None:
        raise HTTPException(status_code=404, detail="Датчик не найден")

    return result


@router.get("/measurements", response_model=list[schemas.MeasurementResponse])
def get_measurements(db: Session = Depends(get_db)):
    return db.query(models.Measurement).all()


@router.get(
    "/sensors/{sensor_id}/measurements",
    response_model=list[schemas.MeasurementResponse],
)
def get_sensor_measurements(sensor_id: int, db: Session = Depends(get_db)):
    sensor = db.query(models.Sensor).filter(models.Sensor.id == sensor_id).first()

    if sensor is None:
        raise HTTPException(status_code=404, detail="Датчик не найден")

    return (
        db.query(models.Measurement)
        .filter(models.Measurement.sensor_id == sensor_id)
        .all()
    )
