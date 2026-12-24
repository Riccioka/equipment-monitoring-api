from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db

router = APIRouter(prefix="/equipment", tags=["Equipment"])


@router.post("/", response_model=schemas.EquipmentResponse)
def create_equipment(equipment: schemas.EquipmentCreate, db: Session = Depends(get_db)):
    new_equipment = models.Equipment(
        name=equipment.name, type=equipment.type, location=equipment.location
    )

    db.add(new_equipment)
    db.commit()
    db.refresh(new_equipment)

    return new_equipment


@router.get("/", response_model=list[schemas.EquipmentResponse])
def get_equipment(db: Session = Depends(get_db)):
    return db.query(models.Equipment).all()


@router.get("/{equipment_id}", response_model=schemas.EquipmentResponse)
def get_equipment_by_id(equipment_id: int, db: Session = Depends(get_db)):
    equipment = (
        db.query(models.Equipment).filter(models.Equipment.id == equipment_id).first()
    )

    if equipment is None:
        raise HTTPException(status_code=404, detail="Оборудование не найдено")

    return equipment
