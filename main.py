from fastapi import FastAPI

from database import Base, engine

from auth import router

from assets import router as asset_router

from allocations import router as allocation_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router)
app.include_router(asset_router)
app.include_router(allocation_router)