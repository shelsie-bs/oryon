from multiprocessing import get_context
from typing import List, Optional

from app.accesAuxDonnes.dao.token_dao import delete_token, get_all_Token, get_token_by_id, get_token_by_user_id, insert_token, revoke_token
from app.services.models.model_token import TokenBase

from passlib.context import CryptContext
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class TokenService:
    def list_tokens(self) -> List[TokenBase]:
        token_data = get_all_Token()
        return [TokenBase(**t) for t in token_data]

    def get_token(self, token_id: int) -> Optional[TokenBase]:
        
        token_data = get_token_by_id(token_id)
        if not token_data:
            return None
        return TokenBase(**token_data)

    def create_token(self, token: TokenBase):
        return insert_token(token)

    def remove_token(self, token_id: int):
        return delete_token(token_id)

   

    def revoke_refresh_token(self, token_id: int):
        return revoke_token(token_id)

    

    def get_token_by_userid(self, user_id) -> List[TokenBase]:
        token_data = get_token_by_user_id(user_id)
        return [TokenBase(**t) for t in token_data]
    
    def hash(self, token: str) -> str:
        return pwd_context.hash(token)

    def verify(self, plain: str, hashed: str) -> bool:
        return pwd_context.verify(plain, hashed)

    def find_by_refresh_token(tself, token_plain: str):
        tokens = get_all_Token()  
        for t in tokens:
            if pwd_context.verify(token_plain, t["refresh_token"]):
                return t
        return None


    def store_new_token(self, refresh_token: str, user_id: int):
        hashed = self.hash(refresh_token)

        token = TokenBase(
            refresh_token=hashed,
            id_utilisateur=user_id,
            is_revoked=False
        )

        return insert_token(token)
