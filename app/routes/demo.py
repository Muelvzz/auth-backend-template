from fastapi import APIRouter, Depends

from ..core.database import get_db
from ..schemas import user
from ..core.auth import get_current_user

router = APIRouter(
    tags=["Demo"]
)

@router.get("/protected", response_model=user.UserOut)
def protected_route(current_user = Depends(get_current_user)):
    return current_user
