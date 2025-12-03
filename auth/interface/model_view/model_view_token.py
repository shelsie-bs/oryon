from pydantic import BaseModel

class TokenView(BaseModel):
    access_token: str
    token_type: str = "bearer"
    refresh_token: str 
