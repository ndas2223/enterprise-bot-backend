from app.core.database import SessionLocal
from app.models.roles import Role
from app.models.users import User
from app.core.security import hash_password

def seed():
    db = SessionLocal()

    # Create Roles
    admin_role = db.query(Role).filter(Role.name == "ADMIN").first()
    if not admin_role:
        admin_role = Role(name="ADMIN")
        db.add(admin_role)

    user_role = db.query(Role).filter(Role.name == "USER").first()
    if not user_role:
        user_role = Role(name="USER")
        db.add(user_role)

    db.commit()

    # Refresh roles after commit
    admin_role = db.query(Role).filter(Role.name == "ADMIN").first()

    # Create Admin User
    admin_user = db.query(User).filter(User.username == "admin").first()
    if not admin_user:
        new_admin = User(
            username="admin",
            password_hash=hash_password("admin123"),
            role_id=admin_role.id,
            active=True
        )
        db.add(new_admin)
        db.commit()
        print("Admin user created successfully!")
    else:
        print("Admin user already exists.")

    db.close()

if __name__ == "__main__":
    seed()