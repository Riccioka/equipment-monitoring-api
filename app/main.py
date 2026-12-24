from fastapi import FastAPI

from app.database import Base, engine
from app.routers import alerts, equipment, measurements, sensors

# Создание таблиц базы данных
Base.metadata.create_all(bind=engine)

# Создание приложения
app = FastAPI(
    title="Equipment Monitoring API",
    description="Система мониторинга состояния оборудования и датчиков",
    version="1.0.0",
)

# Подключение маршрутов
app.include_router(equipment.router)
app.include_router(sensors.router)
app.include_router(measurements.router)
app.include_router(alerts.router)


@app.get("/")
def root():
    return {"message": "Система мониторинга оборудования работает"}
