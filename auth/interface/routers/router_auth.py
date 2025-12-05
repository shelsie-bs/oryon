from fastapi import APIRouter, Body, Depends, Form, HTTPException
from pydantic import BaseModel
from starlette import status

from auth.interface.model_view.model_view_token_refresh import RefreshTokenRequest
from interface.model_view.model_view_token_decoded import TokenViewDecoded
from services.services_auth import create_access_token, issue_token, validate_token

router = APIRouter()

@router.post("/token", status_code=status.HTTP_200_OK)
def authenticate(username: str = Form(...)):
    return issue_token(username)


@router.post("/token/validate", status_code=status.HTTP_200_OK, response_model=TokenViewDecoded)
def validate(token: str = Form(...)) -> TokenViewDecoded:
    return validate_token(token)

"""
@router.post("/token/refresh", status_code=status.HTTP_200_OK)
def refresh_access_token(refresh_token: str = Form(...)):
    from services.services_auth import validate_refresh_token

    token_data = validate_refresh_token(refresh_token)
    new_access_token = create_access_token(token_data.sub)
    return {"access_token": new_access_token}
"""


@router.post("/token/refresh", status_code=status.HTTP_200_OK)
def refresh_access_token(request: RefreshTokenRequest): 
    refresh_token = request.refresh_token
    
    from services.services_auth import validate_refresh_token

    token_data = validate_refresh_token(refresh_token)
    new_access_token = create_access_token(token_data.sub)
    return {"access_token": new_access_token}