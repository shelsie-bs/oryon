import datetime

from pydantic import BaseModel, ConfigDict

class UserView(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nom: str
    prenom: str
    email: str
    role: str
