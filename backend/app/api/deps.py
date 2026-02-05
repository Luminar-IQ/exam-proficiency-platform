from app.core.security import decode_access_token
from app.repositories.in_memory import store, UserRecord


class AuthError(Exception):
    pass


def get_current_user(token: str) -> UserRecord:
    try:
        payload = decode_access_token(token)
    except Exception as exc:
        raise AuthError("Invalid token") from exc
    user_id = payload.get("sub")
    user = store.users.get(user_id)
    if not user:
        raise AuthError("User not found")
    return user


def require_admin(token: str) -> UserRecord:
    user = get_current_user(token)
    if user.role != "admin":
        raise AuthError("Admin access required")
    return user
