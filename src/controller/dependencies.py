from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer

from ..service.jwt_service import JWTData
from .errors import AuthenticationRequiredException

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login", auto_error=False)

class Service:
    def __init__(self):
        pass


def get_service():
    svc = Service()
    return svc

def parse_jwt_user_data(
    token: str = Depends(oauth2_scheme),
    svc: Service = Depends(get_service),
) -> JWTData:
    token = svc.jwt_svc.parse_jwt_user_data(token)
    if not token:
        raise AuthenticationRequiredException

    return token
