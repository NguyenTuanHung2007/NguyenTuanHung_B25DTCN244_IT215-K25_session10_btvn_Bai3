from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session
from database import get_db, engine, Base
import models
import schemas
import user_service

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/inventories", response_model=schemas.InventoryResponse, status_code=status.HTTP_201_CREATED)
def add_inventory(inventory_in: schemas.InventoryCreate, db: Session = Depends(get_db)):
    return user_service.create_inventory_logic(db=db, inventory_data=inventory_in)