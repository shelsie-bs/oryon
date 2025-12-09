from typing import Optional
from pydantic import BaseModel, ValidationError, Field

class TokenBase(BaseModel):
    id: Optional[int] = None
    description: str 
    refresh_token: str
    id_utilisateur: int
    is_revoked : bool

    
class Token(TokenBase):
    id: int
