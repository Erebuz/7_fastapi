from fastapi import APIRouter, Depends

from src.admin.utils import DockerMetrics, get_container_info
from src.auth.utils import Role
from src.db.main import UserResponse
from src.web_secury import RoleChecker

router = APIRouter(prefix="/admin", tags=["admin"])

admin_allow = RoleChecker([Role.ADMIN])


@router.post("/metrics")
async def score(_: UserResponse = Depends(admin_allow)) -> DockerMetrics:
    return get_container_info()
