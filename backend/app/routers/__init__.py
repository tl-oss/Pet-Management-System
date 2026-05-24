from .auth import router as auth_router
from .employees import router as employees_router
from .customers import router as customers_router
from .pets import router as pets_router
from .services import router as services_router
from .medical_records import router as medical_records_router
from .orders import router as orders_router
from .dashboard import router as dashboard_router

__all__ = [
    "auth_router",
    "employees_router",
    "customers_router",
    "pets_router",
    "services_router",
    "medical_records_router",
    "orders_router",
    "dashboard_router"
]
