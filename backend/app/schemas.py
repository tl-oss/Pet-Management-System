from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime, date
from decimal import Decimal


class Token(BaseModel):
    access_token: str
    token_type: str
    username: str
    name: str
    role: str


class TokenData(BaseModel):
    username: Optional[str] = None


class LoginRequest(BaseModel):
    username: str
    password: str


class EmployeeBase(BaseModel):
    username: str
    name: str
    phone: Optional[str] = None
    role: str = "staff"
    status: int = 1


class EmployeeCreate(EmployeeBase):
    password: str


class EmployeeUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    role: Optional[str] = None
    status: Optional[int] = None
    password: Optional[str] = None


class EmployeeResponse(EmployeeBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class CustomerBase(BaseModel):
    name: str
    phone: str
    gender: Optional[str] = None
    birthday: Optional[date] = None
    address: Optional[str] = None
    email: Optional[str] = None
    member_level: str = "普通"
    points: int = 0
    balance: Decimal = Field(default=Decimal("0.00"), max_digits=10, decimal_places=2)
    remark: Optional[str] = None


class CustomerCreate(CustomerBase):
    pass


class CustomerUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    gender: Optional[str] = None
    birthday: Optional[date] = None
    address: Optional[str] = None
    email: Optional[str] = None
    member_level: Optional[str] = None
    points: Optional[int] = None
    balance: Optional[Decimal] = None
    remark: Optional[str] = None


class CustomerResponse(CustomerBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class PetBase(BaseModel):
    customer_id: int
    name: str
    species: str
    breed: Optional[str] = None
    gender: Optional[str] = None
    birthday: Optional[date] = None
    weight: Optional[Decimal] = None
    color: Optional[str] = None
    sterilized: int = 0
    vaccine_status: Optional[str] = None
    avatar: Optional[str] = None
    remark: Optional[str] = None


class PetCreate(PetBase):
    pass


class PetUpdate(BaseModel):
    customer_id: Optional[int] = None
    name: Optional[str] = None
    species: Optional[str] = None
    breed: Optional[str] = None
    gender: Optional[str] = None
    birthday: Optional[date] = None
    weight: Optional[Decimal] = None
    color: Optional[str] = None
    sterilized: Optional[int] = None
    vaccine_status: Optional[str] = None
    avatar: Optional[str] = None
    remark: Optional[str] = None


class PetResponse(PetBase):
    id: int
    customer_name: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ServiceBase(BaseModel):
    name: str
    category: str
    price: Decimal = Field(..., max_digits=10, decimal_places=2)
    duration: Optional[int] = None
    description: Optional[str] = None
    status: int = 1


class ServiceCreate(ServiceBase):
    pass


class ServiceUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    price: Optional[Decimal] = None
    duration: Optional[int] = None
    description: Optional[str] = None
    status: Optional[int] = None


class ServiceResponse(ServiceBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class MedicalRecordBase(BaseModel):
    pet_id: int
    customer_id: int
    visit_date: date
    visit_type: str
    symptoms: Optional[str] = None
    diagnosis: Optional[str] = None
    treatment: Optional[str] = None
    prescription: Optional[str] = None
    doctor: Optional[str] = None
    cost: Decimal = Field(default=Decimal("0.00"), max_digits=10, decimal_places=2)
    next_visit: Optional[date] = None
    remark: Optional[str] = None


class MedicalRecordCreate(MedicalRecordBase):
    pass


class MedicalRecordUpdate(BaseModel):
    pet_id: Optional[int] = None
    customer_id: Optional[int] = None
    visit_date: Optional[date] = None
    visit_type: Optional[str] = None
    symptoms: Optional[str] = None
    diagnosis: Optional[str] = None
    treatment: Optional[str] = None
    prescription: Optional[str] = None
    doctor: Optional[str] = None
    cost: Optional[Decimal] = None
    next_visit: Optional[date] = None
    remark: Optional[str] = None


class MedicalRecordResponse(MedicalRecordBase):
    id: int
    pet_name: Optional[str] = None
    customer_name: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class OrderItemBase(BaseModel):
    service_id: Optional[int] = None
    service_name: str
    quantity: int = 1
    unit_price: Decimal = Field(..., max_digits=10, decimal_places=2)
    subtotal: Decimal = Field(..., max_digits=10, decimal_places=2)
    remark: Optional[str] = None


class OrderItemCreate(OrderItemBase):
    pass


class OrderItemResponse(OrderItemBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class OrderBase(BaseModel):
    customer_id: Optional[int] = None
    pet_id: Optional[int] = None
    total_amount: Decimal = Field(default=Decimal("0.00"), max_digits=10, decimal_places=2)
    discount: Decimal = Field(default=Decimal("0.00"), max_digits=10, decimal_places=2)
    actual_amount: Decimal = Field(default=Decimal("0.00"), max_digits=10, decimal_places=2)
    paid_amount: Decimal = Field(default=Decimal("0.00"), max_digits=10, decimal_places=2)
    payment_method: Optional[str] = None
    status: str = "待支付"
    employee_id: Optional[int] = None
    remark: Optional[str] = None


class OrderCreate(OrderBase):
    items: List[OrderItemCreate] = []


class OrderUpdate(BaseModel):
    customer_id: Optional[int] = None
    pet_id: Optional[int] = None
    total_amount: Optional[Decimal] = None
    discount: Optional[Decimal] = None
    actual_amount: Optional[Decimal] = None
    paid_amount: Optional[Decimal] = None
    payment_method: Optional[str] = None
    status: Optional[str] = None
    employee_id: Optional[int] = None
    remark: Optional[str] = None
    items: Optional[List[OrderItemCreate]] = None


class OrderResponse(OrderBase):
    id: int
    order_no: str
    customer_name: Optional[str] = None
    pet_name: Optional[str] = None
    employee_name: Optional[str] = None
    items: List[OrderItemResponse] = []
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class DashboardStats(BaseModel):
    total_customers: int
    total_pets: int
    today_orders: int
    today_revenue: Decimal
    pending_orders: int
    total_services: int


class PaginatedResponse(BaseModel):
    items: List
    total: int
    page: int
    page_size: int
    total_pages: int
