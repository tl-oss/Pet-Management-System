from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from ..database import get_db
from ..models import Pet, Customer, Employee
from ..schemas import PetCreate, PetUpdate, PetResponse, PaginatedResponse
from ..auth import get_current_active_user

router = APIRouter(prefix="/api/pets", tags=["宠物管理"])


@router.get("", response_model=PaginatedResponse)
def get_pets(
    page: int = 1,
    page_size: int = 10,
    search: Optional[str] = None,
    species: Optional[str] = None,
    customer_id: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_active_user)
):
    query = db.query(Pet)
    
    if search:
        query = query.filter(
            (Pet.name.like(f"%{search}%")) | 
            (Pet.breed.like(f"%{search}%"))
        )
    if species:
        query = query.filter(Pet.species == species)
    if customer_id:
        query = query.filter(Pet.customer_id == customer_id)
    
    total = query.count()
    items = query.order_by(Pet.id.desc()).offset((page - 1) * page_size).limit(page_size).all()
    
    result_items = []
    for item in items:
        resp = PetResponse.model_validate(item)
        resp.customer_name = item.customer.name if item.customer else None
        result_items.append(resp)
    
    return PaginatedResponse(
        items=result_items,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=(total + page_size - 1) // page_size
    )


@router.get("/all", response_model=List[PetResponse])
def get_all_pets(
    customer_id: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_active_user)
):
    query = db.query(Pet)
    if customer_id:
        query = query.filter(Pet.customer_id == customer_id)
    pets = query.order_by(Pet.name).all()
    
    result = []
    for pet in pets:
        resp = PetResponse.model_validate(pet)
        resp.customer_name = pet.customer.name if pet.customer else None
        result.append(resp)
    return result


@router.get("/{pet_id}", response_model=PetResponse)
def get_pet(
    pet_id: int,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_active_user)
):
    pet = db.query(Pet).filter(Pet.id == pet_id).first()
    if not pet:
        raise HTTPException(status_code=404, detail="宠物不存在")
    
    resp = PetResponse.model_validate(pet)
    resp.customer_name = pet.customer.name if pet.customer else None
    return resp


@router.post("", response_model=PetResponse)
def create_pet(
    pet: PetCreate,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_active_user)
):
    customer = db.query(Customer).filter(Customer.id == pet.customer_id).first()
    if not customer:
        raise HTTPException(status_code=400, detail="客户不存在")
    
    db_pet = Pet(**pet.model_dump())
    db.add(db_pet)
    db.commit()
    db.refresh(db_pet)
    
    resp = PetResponse.model_validate(db_pet)
    resp.customer_name = db_pet.customer.name if db_pet.customer else None
    return resp


@router.put("/{pet_id}", response_model=PetResponse)
def update_pet(
    pet_id: int,
    pet_update: PetUpdate,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_active_user)
):
    db_pet = db.query(Pet).filter(Pet.id == pet_id).first()
    if not db_pet:
        raise HTTPException(status_code=404, detail="宠物不存在")
    
    if pet_update.customer_id:
        customer = db.query(Customer).filter(Customer.id == pet_update.customer_id).first()
        if not customer:
            raise HTTPException(status_code=400, detail="客户不存在")
    
    update_data = pet_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_pet, key, value)
    
    db.commit()
    db.refresh(db_pet)
    
    resp = PetResponse.model_validate(db_pet)
    resp.customer_name = db_pet.customer.name if db_pet.customer else None
    return resp


@router.delete("/{pet_id}")
def delete_pet(
    pet_id: int,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_active_user)
):
    db_pet = db.query(Pet).filter(Pet.id == pet_id).first()
    if not db_pet:
        raise HTTPException(status_code=404, detail="宠物不存在")
    
    db.delete(db_pet)
    db.commit()
    return {"message": "删除成功"}
