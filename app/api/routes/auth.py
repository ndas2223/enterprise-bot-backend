from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app.models.users import User
from app.core.security import hash_password
from app.api.deps import get_db, get_current_user, require_role
from app.services.auth_service import login_user


router = APIRouter(prefix="/auth", tags=["Auth"])


# -------------------------
# LOGIN
# -------------------------
@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    result = login_user(db, form_data.username, form_data.password)

    if not result:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return result


# -------------------------
# ADMIN TEST ROUTE
# -------------------------
@router.get("/admin-only")
def admin_only_route(user=Depends(require_role("ADMIN"))):
    return {"message": f"Welcome Admin {user['username']}"}


# -------------------------
# REGISTER (Admin Only)
# -------------------------
class RegisterRequest(BaseModel):
    username: str
    password: str
    role: str  # ADMIN or USER


from app.models.roles import Role

@router.post("/register")
def register(
    request: RegisterRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    if current_user["role"] != "ADMIN":
        return {"error": "Only admin can create users"}

    existing_user = db.query(User).filter(User.username == request.username).first()
    if existing_user:
        return {"error": "Username already exists"}

    # Fetch Role object from DB
    role_obj = db.query(Role).filter(Role.name == request.role).first()
    if not role_obj:
        return {"error": "Invalid role provided"}

    new_user = User(
        username=request.username,
        password_hash=hash_password(request.password),
        role=role_obj   # IMPORTANT: assign Role object
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message": "User created successfully"}