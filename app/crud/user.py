import bcrypt
from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate

# -------------------------
# Password hashing
# -------------------------

def hash_password(password: str) -> str:
    # 72-byte truncation is handled automatically by bcrypt.hashpw
    password_bytes = password.encode("utf-8")
    hashed_bytes = bcrypt.hashpw(password_bytes, bcrypt.gensalt())
    return hashed_bytes.decode("utf-8")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    try:
        password_bytes = plain_password.encode("utf-8")
        hashed_bytes = hashed_password.encode("utf-8")
        return bcrypt.checkpw(password_bytes, hashed_bytes)
    except ValueError:
        # This catches cases where the hash might be improperly formatted
        return False

# -------------------------
# User CRUD
# -------------------------

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email.lower()).first()

def get_user_by_username(db: Session, username: str):
    return db.query(User).filter(User.username == username).first()

def create_user(db: Session, user: UserCreate):
    hashed_password = hash_password(user.password)
    db_user = User(
        username=user.username,
        email=user.email.lower(),
        hashed_password=hashed_password,
        is_active=True
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
def authenticate_user(db: Session, username_or_email: str, password: str):
    # Try username, if not found, try email
    user = get_user_by_username(db, username_or_email) or get_user_by_email(db, username_or_email)
    
    if not user:
        return None
    
    if not verify_password(password, user.hashed_password):
        return None
        
    if not user.is_active:
        return None
        
    return user
