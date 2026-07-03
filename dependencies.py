from fastapi import Depends, HTTPException

from fastapi.security import OAuth2PasswordBearer

from sqlalchemy.orm import Session

from database import get_db

from models import User

from utils import verify_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


# CURRENT USER------------------------------------------

def get_current_user(

    token: str = Depends(oauth2_scheme),

    db: Session = Depends(get_db)

):

    payload = verify_token(token)

    if payload is None:

        raise HTTPException(
            status_code=401,
            detail="Invalid Token"
        )

    email = payload.get("sub")

    user = db.query(User).filter(
        User.email == email
    ).first()

    if user is None:

        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    return user


    # ADMIN ONLY-----------------------------------------------------


def admin_required(

    current_user=Depends(get_current_user)

):

    if current_user.role != "Admin":

        raise HTTPException(

            status_code=403,

            detail="Only Admin Allowed"

        )

    return current_user


