# ==========================================
# KRIKBUZZ LIVE - USER AUTHENTICATION
# ==========================================

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status
)

from fastapi.security import (
    HTTPBearer,
    HTTPAuthorizationCredentials
)

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

# DATABASE
from .database import get_db

# MODELS
from .models import User

# SCHEMAS
from .schemas import (
    UserCreate,
    UserLogin,
    UserResponse,
    TokenResponse
)

# SECURITY
from .security import (
    hash_password,
    verify_password,
    create_access_token,
    decode_access_token
)


# ==========================================
# ROUTER CONFIGURATION
# ==========================================

router = APIRouter(
    prefix="/api/auth",
    tags=["Authentication"]
)

security = HTTPBearer(auto_error=False)


# ==========================================
# 1. GET CURRENT AUTHENTICATED USER
# ==========================================

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):

    if credentials is None:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication token is required",
            headers={"WWW-Authenticate": "Bearer"}
        )

    token = credentials.credentials

    payload = decode_access_token(token)

    if payload is None:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"}
        )

    user_id = payload.get("sub")

    if user_id is None:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication token"
        )

    try:

        user_id = int(user_id)

    except (ValueError, TypeError):

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid user identifier"
        )

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if user is None:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User does not exist"
        )

    if not user.is_active:

        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Your account is disabled"
        )

    return user


# ==========================================
# 2. ADMIN ROLE VERIFICATION
# ==========================================

def get_admin_user(
    current_user: User = Depends(get_current_user)
):

    if current_user.role != "admin":

        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )

    return current_user


# ==========================================
# 3. USER SIGNUP
# ==========================================

@router.post(
    "/signup",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)

def signup(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):

    email = str(user_data.email).lower().strip()

    name = user_data.name.strip()

    if not name:

        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Name cannot be empty"
        )

    if len(user_data.password) < 8:

        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Password must contain at least 8 characters"
        )

    existing_user = db.query(User).filter(
        User.email == email
    ).first()

    if existing_user:

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    new_user = User(

        name=name,

        email=email,

        hashed_password=hash_password(
            user_data.password
        ),

        role="fan",

        is_active=True

    )

    try:

        db.add(new_user)

        db.commit()

        db.refresh(new_user)

    except IntegrityError:

        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    return new_user


# ==========================================
# 4. USER LOGIN
# ==========================================

@router.post(
    "/login",
    response_model=TokenResponse
)

def login(
    login_data: UserLogin,
    db: Session = Depends(get_db)
):

    email = str(login_data.email).lower().strip()

    user = db.query(User).filter(
        User.email == email
    ).first()

    if user is None:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    password_valid = verify_password(
        login_data.password,
        user.hashed_password
    )

    if not password_valid:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    if not user.is_active:

        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Your account is disabled"
        )

    access_token = create_access_token(
        data={
            "sub": str(user.id)
        }
    )

    return {

        "access_token": access_token,

        "token_type": "bearer",

        "user": user

    }


# ==========================================
# 5. GET LOGGED-IN USER PROFILE
# ==========================================

@router.get(
    "/me",
    response_model=UserResponse
)

def get_my_profile(
    current_user: User = Depends(get_current_user)
):

    return current_user


# ==========================================
# 6. ADMIN PROFILE
# ==========================================

@router.get(
    "/admin",
    response_model=UserResponse
)

def admin_profile(
    admin: User = Depends(get_admin_user)
):

    return admin


# ==========================================
# 7. LOGOUT INFORMATION
# ==========================================

@router.post("/logout")

def logout(
    current_user: User = Depends(get_current_user)
):

    return {

        "message": "Logout successful. Please remove the access token from the client.",

        "user": current_user.email

    }


# ==========================================
# END OF AUTHENTICATION MODULE
# ==========================================