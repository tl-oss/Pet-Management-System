from sqlalchemy import Column, Integer, String, DateTime, Date, Float, DECIMAL, Text, ForeignKey, Index
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .database import Base


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    password = Column(String(255), nullable=False)
    name = Column(String(50), nullable=False)
    phone = Column(String(20))
    role = Column(String(20), default="staff", nullable=False)
    status = Column(Integer, default=1, nullable=False)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    orders = relationship("Order", back_populates="employee")


class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False, index=True)
    phone = Column(String(20), nullable=False, index=True)
    gender = Column(String(10))
    birthday = Column(Date)
    address = Column(String(255))
    email = Column(String(100))
    member_level = Column(String(20), default="普通")
    points = Column(Integer, default=0)
    balance = Column(DECIMAL(10, 2), default=0.00)
    remark = Column(Text)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    pets = relationship("Pet", back_populates="customer", cascade="all, delete-orphan")
    medical_records = relationship("MedicalRecord", back_populates="customer", cascade="all, delete-orphan")
    orders = relationship("Order", back_populates="customer")


class Pet(Base):
    __tablename__ = "pets"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False, index=True)
    name = Column(String(50), nullable=False, index=True)
    species = Column(String(30), nullable=False, index=True)
    breed = Column(String(50))
    gender = Column(String(10))
    birthday = Column(Date)
    weight = Column(DECIMAL(5, 2))
    color = Column(String(30))
    sterilized = Column(Integer, default=0)
    vaccine_status = Column(String(50))
    avatar = Column(String(255))
    remark = Column(Text)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    customer = relationship("Customer", back_populates="pets")
    medical_records = relationship("MedicalRecord", back_populates="pet", cascade="all, delete-orphan")
    orders = relationship("Order", back_populates="pet")


class Service(Base):
    __tablename__ = "services"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    category = Column(String(50), nullable=False, index=True)
    price = Column(DECIMAL(10, 2), nullable=False)
    duration = Column(Integer)
    description = Column(Text)
    status = Column(Integer, default=1, nullable=False, index=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    order_items = relationship("OrderItem", back_populates="service")


class MedicalRecord(Base):
    __tablename__ = "medical_records"

    id = Column(Integer, primary_key=True, index=True)
    pet_id = Column(Integer, ForeignKey("pets.id"), nullable=False, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False, index=True)
    visit_date = Column(Date, nullable=False, index=True)
    visit_type = Column(String(50), nullable=False)
    symptoms = Column(Text)
    diagnosis = Column(Text)
    treatment = Column(Text)
    prescription = Column(Text)
    doctor = Column(String(50))
    cost = Column(DECIMAL(10, 2), default=0.00)
    next_visit = Column(Date)
    remark = Column(Text)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    pet = relationship("Pet", back_populates="medical_records")
    customer = relationship("Customer", back_populates="medical_records")


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    order_no = Column(String(32), unique=True, nullable=False, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), index=True)
    pet_id = Column(Integer, ForeignKey("pets.id"), index=True)
    total_amount = Column(DECIMAL(10, 2), default=0.00, nullable=False)
    discount = Column(DECIMAL(10, 2), default=0.00)
    actual_amount = Column(DECIMAL(10, 2), default=0.00, nullable=False)
    paid_amount = Column(DECIMAL(10, 2), default=0.00)
    payment_method = Column(String(30))
    status = Column(String(20), default="待支付", nullable=False, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), index=True)
    remark = Column(Text)
    created_at = Column(DateTime, server_default=func.now(), index=True)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    customer = relationship("Customer", back_populates="orders")
    pet = relationship("Pet", back_populates="orders")
    employee = relationship("Employee", back_populates="orders")
    items = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")


class OrderItem(Base):
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False, index=True)
    service_id = Column(Integer, ForeignKey("services.id"), index=True)
    service_name = Column(String(100), nullable=False)
    quantity = Column(Integer, default=1, nullable=False)
    unit_price = Column(DECIMAL(10, 2), nullable=False)
    subtotal = Column(DECIMAL(10, 2), nullable=False)
    remark = Column(Text)
    created_at = Column(DateTime, server_default=func.now())

    order = relationship("Order", back_populates="items")
    service = relationship("Service", back_populates="order_items")
