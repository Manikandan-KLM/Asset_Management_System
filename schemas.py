from pydantic import BaseModel, EmailStr

class UserRegister(BaseModel):

    username: str
    email: EmailStr
    password: str
    role: str


class UserLogin(BaseModel):

    email: EmailStr
    password: str


class Token(BaseModel):

    access_token: str
    token_type: str



# ASSET SCHEMAS---------------------------------------------


from pydantic import BaseModel
from datetime import date

class AssetCreate(BaseModel):
    asset_name: str
    asset_type: str
    asset_tag: str
    purchase_date: date
    status: str


class AssetUpdate(BaseModel):
    asset_name: str
    asset_type: str
    asset_tag: str
    purchase_date: date
    status: str


class AssetResponse(BaseModel):
    id: int
    asset_name: str
    asset_type: str
    asset_tag: str
    purchase_date: date
    status: str

    class Config:
        from_attributes = True


# ALLOCATION SCHEMAS--------------------------------------------------


from datetime import date
from pydantic import BaseModel

class AllocationCreate(BaseModel):

    asset_id: int

    employee_id: int

    assigned_date: date

    allocation_status: str


class AllocationUpdate(BaseModel):

    return_date: date

    allocation_status: str


class AllocationResponse(BaseModel):

    id: int

    asset_id: int

    employee_id: int

    assigned_date: date

    return_date: date | None

    allocation_status: str

    class Config:
        from_attributes = True