from fastapi import Depends
from fastapi.security import OAuth2PasswordRequestForm
from fastapi import APIRouter

from .dependencies import Service, get_service, parse_jwt_user_data
from ..utils.security import check_password
from .errors import InvalidCredentialsException
from .models.user_auth import AuthorizeUserResponse, GetMyAccountResponse, RegisterUserRequest 
from src.service.jwt_service import JWTData


user_router = APIRouter()


@user_router.get("me", response_model=GetMyAccountResponse)
def get_my_account(
    jwt_data: JWTData = Depends(parse_jwt_user_data),
    svc: Service = Depends(get_service),
) -> dict[str, str]:
    user = svc.repository.get_user_by_id(jwt_data.user_id)
    return user

