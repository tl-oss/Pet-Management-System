from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date
from ..database import get_db
from ..models import MedicalRecord, Pet, Customer, Employee
from ..schemas import MedicalRecordCreate, MedicalRecordUpdate, MedicalRecordResponse, PaginatedResponse
from ..auth import get_current_active_user

router = APIRouter(prefix="/api/medical-records", tags=["医疗记录"])


@router.get("", response_model=PaginatedResponse)
def get_medical_records(
    page: int = 1,
    page_size: int = 10,
    search: Optional[str] = None,
    pet_id: Optional[int] = None,
    customer_id: Optional[int] = None,
    visit_type: Optional[str] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_active_user)
):
    query = db.query(MedicalRecord)
    
    if search:
        query = query.filter(
            (MedicalRecord.symptoms.like(f"%{search}%")) |
            (MedicalRecord.diagnosis.like(f"%{search}%")) |
            (MedicalRecord.doctor.like(f"%{search}%"))
        )
    if pet_id:
        query = query.filter(MedicalRecord.pet_id == pet_id)
    if customer_id:
        query = query.filter(MedicalRecord.customer_id == customer_id)
    if visit_type:
        query = query.filter(MedicalRecord.visit_type == visit_type)
    if start_date:
        query = query.filter(MedicalRecord.visit_date >= start_date)
    if end_date:
        query = query.filter(MedicalRecord.visit_date <= end_date)
    
    total = query.count()
    items = query.order_by(MedicalRecord.visit_date.desc()).offset((page - 1) * page_size).limit(page_size).all()
    
    result_items = []
    for item in items:
        resp = MedicalRecordResponse.model_validate(item)
        resp.pet_name = item.pet.name if item.pet else None
        resp.customer_name = item.customer.name if item.customer else None
        result_items.append(resp)
    
    return PaginatedResponse(
        items=result_items,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=(total + page_size - 1) // page_size
    )


@router.get("/{record_id}", response_model=MedicalRecordResponse)
def get_medical_record(
    record_id: int,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_active_user)
):
    record = db.query(MedicalRecord).filter(MedicalRecord.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="医疗记录不存在")
    
    resp = MedicalRecordResponse.model_validate(record)
    resp.pet_name = record.pet.name if record.pet else None
    resp.customer_name = record.customer.name if record.customer else None
    return resp


@router.post("", response_model=MedicalRecordResponse)
def create_medical_record(
    record: MedicalRecordCreate,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_active_user)
):
    pet = db.query(Pet).filter(Pet.id == record.pet_id).first()
    if not pet:
        raise HTTPException(status_code=400, detail="宠物不存在")
    
    customer = db.query(Customer).filter(Customer.id == record.customer_id).first()
    if not customer:
        raise HTTPException(status_code=400, detail="客户不存在")
    
    db_record = MedicalRecord(**record.model_dump())
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    
    resp = MedicalRecordResponse.model_validate(db_record)
    resp.pet_name = db_record.pet.name if db_record.pet else None
    resp.customer_name = db_record.customer.name if db_record.customer else None
    return resp


@router.put("/{record_id}", response_model=MedicalRecordResponse)
def update_medical_record(
    record_id: int,
    record_update: MedicalRecordUpdate,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_active_user)
):
    db_record = db.query(MedicalRecord).filter(MedicalRecord.id == record_id).first()
    if not db_record:
        raise HTTPException(status_code=404, detail="医疗记录不存在")
    
    if record_update.pet_id:
        pet = db.query(Pet).filter(Pet.id == record_update.pet_id).first()
        if not pet:
            raise HTTPException(status_code=400, detail="宠物不存在")
    
    if record_update.customer_id:
        customer = db.query(Customer).filter(Customer.id == record_update.customer_id).first()
        if not customer:
            raise HTTPException(status_code=400, detail="客户不存在")
    
    update_data = record_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_record, key, value)
    
    db.commit()
    db.refresh(db_record)
    
    resp = MedicalRecordResponse.model_validate(db_record)
    resp.pet_name = db_record.pet.name if db_record.pet else None
    resp.customer_name = db_record.customer.name if db_record.customer else None
    return resp


@router.delete("/{record_id}")
def delete_medical_record(
    record_id: int,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_active_user)
):
    db_record = db.query(MedicalRecord).filter(MedicalRecord.id == record_id).first()
    if not db_record:
        raise HTTPException(status_code=404, detail="医疗记录不存在")
    
    db.delete(db_record)
    db.commit()
    return {"message": "删除成功"}
