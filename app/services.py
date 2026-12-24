import random

from sqlalchemy.orm import Session

from app import models
from app.schemas import MeasurementResult


def process_measurement(db: Session, sensor_id: int, value: float):
    # Поиск датчика
    sensor = db.query(models.Sensor).filter(models.Sensor.id == sensor_id).first()

    if sensor is None:
        return None

    # Проверка допустимых значений
    message = None

    if value < sensor.min_value:
        message = f"Значение ниже допустимого минимума: " f"{value} {sensor.unit}"

    elif value > sensor.max_value:
        message = f"Превышено допустимое значение: " f"{value} {sensor.unit}"

    try:
        # Создание измерения
        measurement = models.Measurement(sensor_id=sensor_id, value=value)

        db.add(measurement)
        db.flush()

        # Создание предупреждения при отклонении
        if message is not None:
            alert = models.Alert(
                sensor_id=sensor_id, measurement_id=measurement.id, message=message
            )

            db.add(alert)

        db.commit()
        db.refresh(measurement)

    except Exception:
        db.rollback()
        raise

    # Формирование результата
    return MeasurementResult(
        id=measurement.id,
        sensor_id=measurement.sensor_id,
        value=measurement.value,
        timestamp=measurement.timestamp,
        status="warning" if message else "normal",
        message=message,
    )


def generate_sensor_value(sensor: models.Sensor) -> float:
    # Размер допустимого диапазона
    value_range = sensor.max_value - sensor.min_value

    # Генерация случайного значения
    value = random.uniform(
        sensor.min_value - value_range * 0.1, sensor.max_value + value_range * 0.1
    )

    return round(value, 2)
