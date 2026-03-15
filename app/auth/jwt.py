# # 
# from datetime import datetime, timedelta, timezone
# from jose import JWTError, jwt
# from app.config import JWT_SECRET_KEY, ACCESS_TOKEN_EXPIRE_MINUTES, ALGORITHM

# def create_access_token(data: dict):
#     to_encode = data.copy()
    
#     # Use timezone.utc to ensure the token expiration is absolute
#     expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    
#     to_encode.update({"exp": expire})
    
#     # Encode the token
#     return jwt.encode(to_encode, JWT_SECRET_KEY, algorithm=ALGORITHM)

# def verify_token(token: str):
#     try:
#         # jwt.decode automatically checks the 'exp' claim present in the payload
#         # and raises a ExpiredSignatureError if the current time is past the expiry
#         payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=[ALGORITHM])
#         return payload
#     except JWTError:
#         # This catches expired tokens, invalid signatures, etc.
#         return None
    
    
    
from datetime import datetime, timedelta, timezone
from jose import JWTError, jwt
from app.config import JWT_SECRET_KEY, ACCESS_TOKEN_EXPIRE_MINUTES, ALGORITHM

def create_access_token(data: dict):
    to_encode = data.copy()
    
    # Use timezone.utc for absolute consistency
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp": expire})
    
    # Encode with the configured secret and algorithm
    return jwt.encode(to_encode, JWT_SECRET_KEY, algorithm=ALGORITHM)

def verify_token(token: str):
    try:
        # jwt.decode checks the 'exp' claim automatically
        payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        # Returns None if token is expired or invalid
        return None