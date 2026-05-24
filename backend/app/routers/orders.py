from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date, datetime
from decimal import Decimal
from ..database import get_db
from ..models import Order, OrderItem, Customer, Pet, Service, Employee
from ..schemas import OrderCreate, OrderUpdate, OrderResponse, PaginatedResponse
from ..auth import get_current_active_user

router = APIRouter(prefix="/api/orders", tags=["订单管理"])


def generate_order_no(db: Session) -> str:
    today = datetime.now().strftime("%Y%m%d")
    prefix = f"ORD{today}"
    last_order = db.query(Order).filter(Order.order_no.like(f"{prefix}%")).order_by(Order.order_no.desc()).first()
    if last_order:
        seq = int(last_order.order_no[-4:]) + 1
    else:
        seq = 1
    return f"{prefix}{seq:04d}"


@router.get("", response_model=PaginatedResponse)
def get_orders(
    page: int = 1,
    page_size: int = 10,
    search: Optional[str] = None,
    status: Optional[str] = None,
    customer_id: Optional[int] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_active_user)
):
    query = db.query(Order)
    
    if search:
        query = query.filter(Order.order_no.like(f"%{search}%"))
    if status:
        query = query.filter(Order.status == status)
    if customer_id:
        query = query.filter(Order.customer_id == customer_id)
    if start_date:
        query = query.filter(Order.created_at >= start_date)
    if end_date:
        query = query.filter(Order.created_at <= end_date)
    
    total = query.count()
    items = query.order_by(Order.created_at.desc()).offset((page - 1) * page_size).limit(page_size).all()
    
    result_items = []
    for item in items:
        resp = OrderResponse.model_validate(item)
        resp.customer_name = item.customer.name if item.customer else None
        resp.pet_name = item.pet.name if item.pet else None
        resp.employee_name = item.employee.name if item.employee else None
        result_items.append(resp)
    
    return PaginatedResponse(
        items=result_items,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=(total + page_size - 1) // page_size
    )


@router.get("/{order_id}", response_model=OrderResponse)
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_active_user)
):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="订单不存在")
    
    resp = OrderResponse.model_validate(order)
    resp.customer_name = order.customer.name if order.customer else None
    resp.pet_name = order.pet.name if order.pet else None
    resp.employee_name = order.employee.name if order.employee else None
    return resp


@router.post("", response_model=OrderResponse)
def create_order(
    order: OrderCreate,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_active_user)
):
    order_no = generate_order_no(db)
    
    db_order = Order(
        order_no=order_no,
        customer_id=order.customer_id,
        pet_id=order.pet_id,
        total_amount=order.total_amount,
        discount=order.discount,
        actual_amount=order.actual_amount,
        paid_amount=order.paid_amount,
        payment_method=order.payment_method,
        status=order.status,
        employee_id=current_user.id,
        remark=order.remark
    )
    db.add(db_order)
    db.flush()
    
    for item in order.items:
        db_item = OrderItem(
            order_id=db_order.id,
            service_id=item.service_id,
            service_name=item.service_name,
            quantity=item.quantity,
            unit_price=item.unit_price,
            subtotal=item.subtotal,
            remark=item.remark
        )
        db.add(db_item)
    
    db.commit()
    db.refresh(db_order)
    
    resp = OrderResponse.model_validate(db_order)
    resp.customer_name = db_order.customer.name if db_order.customer else None
    resp.pet_name = db_order.pet.name if db_order.pet else None
    resp.employee_name = db_order.employee.name if db_order.employee else None
    return resp


@router.put("/{order_id}", response_model=OrderResponse)
def update_order(
    order_id: int,
    order_update: OrderUpdate,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_active_user)
):
    db_order = db.query(Order).filter(Order.id == order_id).first()
    if not db_order:
        raise HTTPException(status_code=404, detail="订单不存在")
    
    update_data = order_update.model_dump(exclude_unset=True, exclude={"items"})
    for key, value in update_data.items():
        setattr(db_order, key, value)
    
    if order_update.items is not None:
        db.query(OrderItem).filter(OrderItem.order_id == order_id).delete()
        for item in order_update.items:
            db_item = OrderItem(
                order_id=db_order.id,
                service_id=item.service_id,
                service_name=item.service_name,
                quantity=item.quantity,
                unit_price=item.unit_price,
                subtotal=item.subtotal,
                remark=item.remark
            )
            db.add(db_item)
    
    db.commit()
    db.refresh(db_order)
    
    resp = OrderResponse.model_validate(db_order)
    resp.customer_name = db_order.customer.name if db_order.customer else None
    resp.pet_name = db_order.pet.name if db_order.pet else None
    resp.employee_name = db_order.employee.name if db_order.employee else None
    return resp


@router.delete("/{order_id}")
def delete_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_active_user)
):
    db_order = db.query(Order).filter(Order.id == order_id).first()
    if not db_order:
        raise HTTPException(status_code=404, detail="订单不存在")
    
    db.delete(db_order)
    db.commit()
    return {"message": "删除成功"}
