from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers import (
    auth_router,
    employees_router,
    customers_router,
    pets_router,
    services_router,
    medical_records_router,
    orders_router,
    dashboard_router
)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="宠物管理系统 API",
    description="宠物店和宠物医院管理系统后端API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(employees_router)
app.include_router(customers_router)
app.include_router(pets_router)
app.include_router(services_router)
app.include_router(medical_records_router)
app.include_router(orders_router)
app.include_router(dashboard_router)


@app.get("/")
def root():
    return {
        "message": "欢迎使用宠物管理系统 API",
        "docs": "/docs",
        "version": "1.0.0"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
