# Тест добавления оборудования
def test_create_equipment(client):
    response = client.post(
        "/equipment/",
        json={
            "name": "Тестовый двигатель",
            "type": "Электродвигатель",
            "location": "Цех № 1",
        },
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Тестовый двигатель"


# Тест добавления датчика
def test_create_sensor(client):
    equipment = client.post(
        "/equipment/",
        json={"name": "Двигатель", "type": "Электродвигатель", "location": "Цех № 1"},
    )

    equipment_id = equipment.json()["id"]

    response = client.post(
        "/sensors/",
        json={
            "equipment_id": equipment_id,
            "name": "Датчик температуры",
            "sensor_type": "temperature",
            "unit": "C",
            "min_value": 0,
            "max_value": 80,
        },
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Датчик температуры"


# Тест создания измерения в допустимом диапазоне
def test_normal_measurement(client):
    equipment = client.post(
        "/equipment/",
        json={"name": "Двигатель", "type": "Электродвигатель", "location": "Цех № 1"},
    )

    equipment_id = equipment.json()["id"]

    sensor = client.post(
        "/sensors/",
        json={
            "equipment_id": equipment_id,
            "name": "Датчик температуры",
            "sensor_type": "temperature",
            "unit": "C",
            "min_value": 0,
            "max_value": 80,
        },
    )

    sensor_id = sensor.json()["id"]

    response = client.post("/measurements", json={"sensor_id": sensor_id, "value": 65})

    assert response.status_code == 200
    assert response.json()["status"] == "normal"
    assert response.json()["value"] == 65


# Тест создания предупреждения при превышении нормы
def test_warning_measurement(client):
    equipment = client.post(
        "/equipment/",
        json={"name": "Двигатель", "type": "Электродвигатель", "location": "Цех № 1"},
    )

    equipment_id = equipment.json()["id"]

    sensor = client.post(
        "/sensors/",
        json={
            "equipment_id": equipment_id,
            "name": "Датчик температуры",
            "sensor_type": "temperature",
            "unit": "C",
            "min_value": 0,
            "max_value": 80,
        },
    )

    sensor_id = sensor.json()["id"]

    response = client.post("/measurements", json={"sensor_id": sensor_id, "value": 95})

    assert response.status_code == 200
    assert response.json()["status"] == "warning"
    assert "Превышено" in response.json()["message"]


# Тест сохранения предупреждения в базе данных
def test_alert_creation(client):
    equipment = client.post(
        "/equipment/",
        json={"name": "Двигатель", "type": "Электродвигатель", "location": "Цех № 1"},
    )

    equipment_id = equipment.json()["id"]

    sensor = client.post(
        "/sensors/",
        json={
            "equipment_id": equipment_id,
            "name": "Датчик температуры",
            "sensor_type": "temperature",
            "unit": "C",
            "min_value": 0,
            "max_value": 80,
        },
    )

    sensor_id = sensor.json()["id"]

    client.post("/measurements", json={"sensor_id": sensor_id, "value": 95})

    response = client.get("/alerts/")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["sensor_id"] == sensor_id


# Тест обращения к несуществующему датчику
def test_measurement_for_missing_sensor(client):
    response = client.post("/measurements", json={"sensor_id": 999, "value": 50})

    assert response.status_code == 404
    assert response.json()["detail"] == "Датчик не найден"
