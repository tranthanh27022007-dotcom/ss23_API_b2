from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer

from database import TOKENS


oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login"
)


def get_current_user(
    token: str = Depends(oauth2_scheme),
):
    user = TOKENS.get(token)

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid token",
        )

    return user


def require_active_user(
    current_user: dict = Depends(get_current_user),
):
    if not current_user["is_active"]:
        raise HTTPException(
            status_code=403,
            detail="User account is inactive",
        )

    return current_user


def require_admin(
    current_user: dict = Depends(require_active_user),
):
    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin permission required",
        )

    return current_user