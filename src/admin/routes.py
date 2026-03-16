from fastapi import APIRouter, Depends

from src.admin.utils import AdminMetrics, get_metrics
from src.auth.utils import Role
from src.db.main import UserResponse
from src.logger import LoggingRoute
from src.web_secury import RoleChecker

router = APIRouter(prefix="/admin", tags=["admin"], route_class=LoggingRoute)

admin_allow = RoleChecker([Role.ADMIN])


@router.get("/metrics")
async def score(_: UserResponse = Depends(admin_allow)) -> AdminMetrics:
    return await get_metrics()
