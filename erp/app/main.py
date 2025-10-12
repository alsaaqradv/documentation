from fastapi import FastAPI
from . import models
from .database import engine
from .routers import sales, inventory, accounting

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Lightweight ERP")

app.include_router(sales.router)
app.include_router(inventory.router)
app.include_router(accounting.router)
