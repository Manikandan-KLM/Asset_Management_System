from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Allocation, Asset, User
from schemas import AllocationCreate, AllocationUpdate, AllocationResponse

router = APIRouter(prefix="/allocations",tags=["Allocations"])


# POST ALLOCATIONS-------------------------------------------------------------------

@router.post("/")
def create_allocation(
    allocation: AllocationCreate,
    db: Session = Depends(get_db)
):

    asset = db.query(Asset).filter(
        Asset.id == allocation.asset_id
    ).first()

    if not asset:
        raise HTTPException(404, "Asset not found")

    employee = db.query(User).filter(
        User.id == allocation.employee_id
    ).first()

    if not employee:
        raise HTTPException(404, "Employee not found")

    active = db.query(Allocation).filter(
        Allocation.asset_id == allocation.asset_id,
        Allocation.allocation_status == "Assigned"
    ).first()

    if active:
        raise HTTPException(
            status_code=400,
            detail="Asset already assigned"
        )

    new_allocation = Allocation(
        asset_id=allocation.asset_id,
        employee_id=allocation.employee_id,
        assigned_date=allocation.assigned_date,
        allocation_status="Assigned"
    )

    asset.status = "Assigned"

    db.add(new_allocation)

    db.commit()

    db.refresh(new_allocation)

    return {
        "message": "Asset Assigned Successfully",
        "allocation": new_allocation
    }

# GET ALL--------------------------------------------------

@router.get("/", response_model=list[AllocationResponse])
def get_allocations(db: Session = Depends(get_db)):

    return db.query(Allocation).all()


# GET ID-------------------------------------------------------


@router.get("/{allocation_id}",
response_model=AllocationResponse)

def get_allocation(
    allocation_id: int,
    db: Session = Depends(get_db)
):

    allocation = db.query(Allocation).filter(
        Allocation.id == allocation_id
    ).first()

    if not allocation:

        raise HTTPException(
            404,
            "Allocation not found"
        )

    return allocation


# PUT ID-----------------------------------------------------

@router.put("/{allocation_id}")
def return_asset(
    allocation_id: int,
    update: AllocationUpdate,
    db: Session = Depends(get_db)
):

    allocation = db.query(Allocation).filter(
        Allocation.id == allocation_id
    ).first()

    if not allocation:
        raise HTTPException(
            404,
            "Allocation not found"
        )

    allocation.return_date = update.return_date

    allocation.allocation_status = update.allocation_status

    asset = db.query(Asset).filter(
        Asset.id == allocation.asset_id
    ).first()

    if update.allocation_status == "Returned":
        asset.status = "Available"

    elif update.allocation_status == "Lost":
        asset.status = "Lost"

    db.commit()

    return {
        "message": "Allocation Updated"
    }

# API View Assets Assigned to an Employee-------------------------


@router.get("/employee/{employee_id}")

def employee_assets(
    employee_id: int,
    db: Session = Depends(get_db)
):

    allocations = db.query(Allocation).filter(
        Allocation.employee_id == employee_id,
        Allocation.allocation_status == "Assigned"
    ).all()

    return allocations



# PROTECT ALLOCATION APIs----------------------------------------


from dependencies import admin_required


# POST-------------------------------------------------------------


@router.post("/")
def create_allocation(

    allocation: AllocationCreate,

    db: Session = Depends(get_db),

    current_user=Depends(admin_required)

):

    pass


# PUT ------------------------------------------------------------------------


@router.put("/{id}")
def update_allocation(

    id: int,

    update: AllocationUpdate,

    db: Session = Depends(get_db),

    current_user=Depends(admin_required)

):

    pass


# GET CURRENT USER-------------------------------------------


from dependencies import get_current_user


@router.get("/my-assets")

def my_assets(

    current_user=Depends(get_current_user),

    db: Session = Depends(get_db)

):

    assets = db.query(Allocation).filter(

        Allocation.employee_id == current_user.id,

        Allocation.allocation_status == "Assigned"

    ).all()

    return assets