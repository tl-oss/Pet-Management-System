from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from ..database import get_db
from ..models import Service, Employee
from ..schemas import ServiceCreate, ServiceUpdate, ServiceResponse, PaginatedResponse
from ..auth import get_current_active_user

router = APIRouter(prefix="/api/services", tags=["服务项目"])


@router.get("", response_model=PaginatedResponse)
def get_services(
    page: int = 1,
    page_size: int = 10,
    search: Optional[str] = None,
    category: Optional[str] = None,
    status: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_active_user)
):
    query = db.query(Service)
    
    if search:
        query = query.filter(Service.name.like(f"%{search}%"))
    if category:
        query = query.filter(Service.category == category)
    if status is not None:
        query = query.filter(Service.status == status)
    
    total = query.count()
    items = query.order_by(Service.id.desc()).offset((page - 1) * page_size).limit(page_size).all()
    
    return PaginatedResponse(
        items=[ServiceResponse.model_validate(item) for item in items],
        total=total,
        page=page,
        page_size=page_size,
        total_pages=(total + page_size - 1) // page_size
    )


@router.get("/all", response_model=List[ServiceResponse])
def get_all_services(
    category: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_active_user)
):
    query = db.query(Service).filter(Service.status == 1)
    if category:
        query = query.filter(Service.category == category)
    services = query.order_by(Service.name).all()
    return [ServiceResponse.model_validate(s) for s in services]


@router.get("/{service_id}", response_model=ServiceResponse)
def get_service(
    service_id: int,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_active_user)
):
    service = db.query(Service).filter(Service.id == service_id).first()
    if not service:
        raise HTTPException(status_code=404, detail="服务项目不存在")
    return ServiceResponse.model_validate(service)


@router.post("", response_model=ServiceResponse)
def create_service(
    service: ServiceCreate,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_active_user)
):
    db_service = Service(**service.model_dump())
    db.add(db_service)
    db.commit()
    db.refresh(db_service)
    return ServiceResponse.model_validate(db_service)


@router.put("/{service_id}", response_model=ServiceResponse)
def update_service(
    service_id: int,
    service_update: ServiceUpdate,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_active_user)
):
    db_service = db.query(Service).filter(Service.id == service_id).first()
    if not db_service:
        raise HTTPException(status_code=404, detail="服务项目不存在")
    
    update_data = service_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_service, key, value)
    
    db.commit()
    db.refresh(db_service)
    return ServiceResponse.model_validate(db_service)


@router.delete("/{service_id}")
def delete_service(
    service_id: int,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_active_user)
):
    db_service = db.query(Service).filter(Service.id == service_id).first()
    if not db_service:
        raise HTTPException(status_code=404, detail="服务项目不存在")
    
    db.delete(db_service)
    db.commit()
    return {"message": "删除成功"}
