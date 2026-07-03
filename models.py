from sqlalchemy import Column, Integer, String
from database import Base
from sqlalchemy.orm import relationship

class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    username = Column(String, unique=True)

    email = Column(String, unique=True)

    password = Column(String)

    role = Column(String)

    allocations = relationship("Allocation", back_populates="employee")



# ASSET MODEL-------------------------------------------------------


from sqlalchemy import Column, Integer, String, Date, Boolean
from sqlalchemy.orm import relationship

class Asset(Base):
    __tablename__ = "assets"

    id = Column(Integer, primary_key=True, index=True)
    asset_name = Column(String, nullable=False)
    asset_type = Column(String, nullable=False)
    asset_tag = Column(String, unique=True, nullable=False)
    purchase_date = Column(Date, nullable=False)
    status = Column(String, default="Available")
    is_deleted = Column(Boolean, default=False)
    allocations = relationship("Allocation", back_populates="asset")


# ALLOCATIONS-------------------------------------------------------


from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship

class Allocation(Base):

    __tablename__ = "allocations"

    id = Column(Integer, primary_key=True, index=True)

    asset_id = Column(Integer, ForeignKey("assets.id"))

    employee_id = Column(Integer, ForeignKey("users.id"))

    assigned_date = Column(Date)

    return_date = Column(Date, nullable=True)

    allocation_status = Column(String)

    asset = relationship("Asset", back_populates="allocations")

    employee = relationship("User", back_populates="allocations")


