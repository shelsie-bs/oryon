from typing import List, Optional

from app.accesAuxDonnes.dao.token_dao import delete_token, get_all_Token, get_token_by_id, get_token_by_user_id, insert_token, revoke_token
from app.services.models.model_token import TokenBase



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

   

    def revoke_token(self, token_id: int):
        return revoke_token(token_id)

    

    def get_token_by_user_id(self, user_id) -> List[TokenBase]:
        token_data = get_token_by_user_id(user_id)
        return [TokenBase(**t) for t in token_data]

