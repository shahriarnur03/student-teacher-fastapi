from fastapi import Header, HTTPException
from core.security import UserRole


class CurrentUser:
    def __init__(self, user_id: int, role: UserRole):
        self.id = user_id
        self.role = role
    
def get_current_user(
    x_user_id: int = Header(...),
    x_role: UserRole = Header(...)
):
    return CurrentUser(user_id=x_user_id, role=x_role)

def required_roles(user: CurrentUser, allow_roles: list[UserRole]):
    if user.role not in allow_roles:
        raise HTTPException(status_code=103, detail="Permission denied")
        