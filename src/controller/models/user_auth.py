
from typing import Any
from pydantic import Field
from src.core.utils import AppModel


class AuthorizeUserResponse(AppModel):
    access_token: str
    token_type: str = "Bearer"


class GetMyAccountResponse(AppModel):
    id: Any = Field(alias="_id")
    email: str


class RegisterUserRequest(AppModel):
    email: str
    password: str


class RegisterUserResponse(AppModel):
    email: str
