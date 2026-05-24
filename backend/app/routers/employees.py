from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from ..database import get_db
from ..models import Employee
from ..schemas import EmployeeCreate, EmployeeUpdate, EmployeeResponse, PaginatedResponse
from ..auth import get_admin_user, get_password_hash

router = APIRouter(prefix="/api/employees", tags=["员工管理"])


@router.get("", response_model=PaginatedResponse)
def get_employees(
    page: int = 1,
    page_size: int = 10,
    search: Optional[str] = None,
    role: Optional[str] = None,
    status: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_admin_user)
):
    query = db.query(Employee)
    
    if search:
        query = query.filter(
            (Employee.name.like(f"%{search}%")) | 
            (Employee.username.like(f"%{search}%")) |
            (Employee.phone.like(f"%{search}%"))
        )
    if role:
        query = query.filter(Employee.role == role)
    if status is not None:
        query = query.filter(Employee.status == status)
    
    total = query.count()
    items = query.order_by(Employee.id.desc()).offset((page - 1) * page_size).limit(page_size).all()
    
    return PaginatedResponse(
        items=[EmployeeResponse.model_validate(item) for item in items],
        total=total,
        page=page,
        page_size=page_size,
        total_pages=(total + page_size - 1) // page_size
    )


@router.get("/all", response_model=List[EmployeeResponse])
def get_all_employees(
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_admin_user)
):
    employees = db.query(Employee).filter(Employee.status == 1).order_by(Employee.name).all()
    return [EmployeeResponse.model_validate(emp) for emp in employees]


@router.get("/{employee_id}", response_model=EmployeeResponse)
def get_employee(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_admin_user)
):
    employee = db.query(Employee).filter(Employee.id == employee_id).first()
    if not employee:
        raise HTTPException(status_code=404, detail="员工不存在")
    return EmployeeResponse.model_validate(employee)


@router.post("", response_model=EmployeeResponse)
def create_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_admin_user)
):
    existing = db.query(Employee).filter(Employee.username == employee.username).first()
    if existing:
        raise HTTPException(status_code=400, detail="用户名已存在")
    
    hashed_password = get_password_hash(employee.password)
    db_employee = Employee(
        username=employee.username,
        password=hashed_password,
        name=employee.name,
        phone=employee.phone,
        role=employee.role,
        status=employee.status
    )
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return EmployeeResponse.model_validate(db_employee)


@router.put("/{employee_id}", response_model=EmployeeResponse)
def update_employee(
    employee_id: int,
    employee_update: EmployeeUpdate,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_admin_user)
):
    db_employee = db.query(Employee).filter(Employee.id == employee_id).first()
    if not db_employee:
        raise HTTPException(status_code=404, detail="员工不存在")
    
    update_data = employee_update.model_dump(exclude_unset=True)
    if "password" in update_data and update_data["password"]:
        update_data["password"] = get_password_hash(update_data["password"])
    
    for key, value in update_data.items():
        setattr(db_employee, key, value)
    
    db.commit()
    db.refresh(db_employee)
    return EmployeeResponse.model_validate(db_employee)


@router.delete("/{employee_id}")
def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_admin_user)
):
    if employee_id == current_user.id:
        raise HTTPException(status_code=400, detail="不能删除自己")
    
    db_employee = db.query(Employee).filter(Employee.id == employee_id).first()
    if not db_employee:
        raise HTTPException(status_code=404, detail="员工不存在")
    
    db.delete(db_employee)
    db.commit()
    return {"message": "删除成功"}
