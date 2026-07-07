from sqlalchemy.orm import Session
from models import InventoryModel
from schemas import InventoryCreate
from fastapi import HTTPException, status

def create_inventory_logic(db: Session, inventory_data: InventoryCreate):
    existing_item = db.query(InventoryModel).filter(
        InventoryModel.warehouse_code == inventory_data.warehouse_code
    ).first()

    if existing_item:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã kho vận đã tồn tại trên hệ thống, không thể tạo trùng"
        )

    new_inventory = InventoryModel(
        warehouse_code=inventory_data.warehouse_code,
        location=inventory_data.location
    )
    
    try:
        db.add(new_inventory)
        db.commit()
        db.refresh(new_inventory)
        return new_inventory
    except Exception:
        db.rollback()
        raise HTTPException(status_code=500, detail="Lỗi hệ thống khi lưu trữ")