from sqlalchemy.orm import Session
from app.models.users import User
from app.models.roles import Role
from app.core.security import verify_password, create_access_token


def authenticate_user(db: Session, username: str, password: str):
    user = db.query(User).filter(User.username == username).first()

    if not user:
        return None

    if not verify_password(password, user.password_hash):
        return None

    return user


def login_user(db: Session, username: str, password: str):
    user = authenticate_user(db, username, password)

    if not user:
        return None

    role_name = user.role.name

    token = create_access_token({
        "sub": user.username,
        "role": role_name
    })

    return {
        "access_token": token,
        "username": user.username,
        "role": role_name
    }