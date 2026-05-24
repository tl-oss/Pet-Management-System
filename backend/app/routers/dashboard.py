from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import date
from decimal import Decimal
from ..database import get_db
from ..models import Customer, Pet, Order, Service, Employee
from ..schemas import DashboardStats
from ..auth import get_current_active_user

router = APIRouter(prefix="/api/dashboard", tags=["仪表板"])


@router.get("/stats", response_model=DashboardStats)
def get_dashboard_stats(
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_active_user)
):
    today = date.today()
    
    total_customers = db.query(func.count(Customer.id)).scalar()
    total_pets = db.query(func.count(Pet.id)).scalar()
    total_services = db.query(func.count(Service.id)).filter(Service.status == 1).scalar()
    
    today_orders = db.query(func.count(Order.id)).filter(
        func.date(Order.created_at) == today
    ).scalar()
    
    today_revenue = db.query(func.coalesce(func.sum(Order.paid_amount), Decimal('0.00'))).filter(
        func.date(Order.created_at) == today
    ).scalar()
    
    pending_orders = db.query(func.count(Order.id)).filter(
        Order.status.in_(["待支付", "进行中"])
    ).scalar()
    
    return DashboardStats(
        total_customers=total_customers or 0,
        total_pets=total_pets or 0,
        today_orders=today_orders or 0,
        today_revenue=today_revenue or Decimal('0.00'),
        pending_orders=pending_orders or 0,
        total_services=total_services or 0
    )
