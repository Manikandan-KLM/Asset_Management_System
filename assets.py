from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from database import get_db
from models import Asset
from schemas import AssetCreate, AssetUpdate, AssetResponse
from sqlalchemy import or_

router = APIRouter(prefix="/assets",tags=["Assets"])

# POST ASSET----------------------------------------

@router.post("/")
def create_asset(asset: AssetCreate, db: Session = Depends(get_db)):

    existing = db.query(Asset).filter(
        Asset.asset_tag == asset.asset_tag
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Asset Tag already exists"
        )

    new_asset = Asset(
        asset_name=asset.asset_name,
        asset_type=asset.asset_type,
        asset_tag=asset.asset_tag,
        purchase_date=asset.purchase_date,
        status=asset.status
    )

    db.add(new_asset)
    db.commit()
    db.refresh(new_asset)

    return {
        "message": "Asset Created Successfully",
        "asset": new_asset
    }

# GET ASSETS--------------------------------------------------------

@router.get("/", response_model=list[AssetResponse])
def get_assets(db: Session = Depends(get_db)):

    assets = db.query(Asset).filter(
        Asset.is_deleted == False
    ).all()

    return assets


# GET ASSETS ID----------------------------------------------------------


@router.get("/{asset_id}", response_model=AssetResponse)
def get_asset(asset_id: int, db: Session = Depends(get_db)):

    asset = db.query(Asset).filter(
        Asset.id == asset_id,
        Asset.is_deleted == False
    ).first()

    if not asset:
        raise HTTPException(
            status_code=404,
            detail="Asset not found"
        )

    return asset


# PUT ASSETS ID-----------------------------------------------------

@router.put("/{asset_id}")
def update_asset(
    asset_id: int,
    updated_asset: AssetUpdate,
    db: Session = Depends(get_db)
):

    asset = db.query(Asset).filter(
        Asset.id == asset_id,
        Asset.is_deleted == False
    ).first()

    if not asset:
        raise HTTPException(
            status_code=404,
            detail="Asset not found"
        )

    asset.asset_name = updated_asset.asset_name
    asset.asset_type = updated_asset.asset_type
    asset.asset_tag = updated_asset.asset_tag
    asset.purchase_date = updated_asset.purchase_date
    asset.status = updated_asset.status

    db.commit()
    db.refresh(asset)

    return {
        "message": "Asset Updated Successfully",
        "asset": asset
    }


    # DELETE ASSETS ID---------------------------------------------


@router.delete("/{asset_id}")
def delete_asset(asset_id: int, db: Session = Depends(get_db)):

    asset = db.query(Asset).filter(
        Asset.id == asset_id,
        Asset.is_deleted == False
    ).first()

    if not asset:
        raise HTTPException(
            status_code=404,
            detail="Asset not found"
        )

    asset.is_deleted = True

    db.commit()

    return {
        "message": "Asset Deleted Successfully"
    }


# SEARCH ASSETS---------------------------------------------------------


@router.get("/search")

def search_asset(
    keyword: str,
    db: Session = Depends(get_db)
):

    assets = db.query(Asset).filter(

        or_(

            Asset.asset_name.ilike(f"%{keyword}%"),

            Asset.asset_tag.ilike(f"%{keyword}%")

        ),

        Asset.is_deleted == False

    ).all()

    return assets


# FILTER ASSETS------------------------------------------------------


@router.get("/status")

def filter_status(
    status: str,
    db: Session = Depends(get_db)
):

    assets = db.query(Asset).filter(

        Asset.status == status,

        Asset.is_deleted == False

    ).all()

    return assets


# PAGINATION-----------------------------------------------------


@router.get("/")

def get_assets(

    page: int = Query(1, ge=1),

    limit: int = Query(5, ge=1),

    db: Session = Depends(get_db)

):

    skip = (page - 1) * limit

    assets = db.query(Asset).filter(

        Asset.is_deleted == False

    ).offset(skip).limit(limit).all()

    return assets


# PROTECT ASSET API------------------POST------------------------------------

from dependencies import admin_required


@router.post("/")
def create_asset(

    asset: AssetCreate,

    db: Session = Depends(get_db),

    current_user=Depends(admin_required)

):
    
    pass
    

# PUT-----------------------------------------------------------------------------


@router.put("/{asset_id}")
def update_asset(

    asset_id: int,

    asset: AssetUpdate,

    db: Session = Depends(get_db),

    current_user=Depends(admin_required)

):

    pass


# DELETE---------------------------------------------------------


@router.delete("/{asset_id}")
def delete_asset(

    asset_id: int,

    db: Session = Depends(get_db),

    current_user=Depends(admin_required)

):

    pass