from typing import Optional
from pydantic import BaseModel

class TokenView(BaseModel):
    access_token: Optional[str] = None
    token_type: str = "bearer"
    refresh_token: Optional[str] = None