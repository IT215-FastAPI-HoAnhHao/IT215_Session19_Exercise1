from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from schemas import WarehouseCreate, PackageUpdate
from  models import Warehouse, Package, Waybill


def create_warehouse(db : Session, warehouse : WarehouseCreate ):
   
    try:
        new_warehouse =  Warehouse(**warehouse.model_dump())
        db.add(new_warehouse)
        db.commit()
        db.refresh(new_warehouse)
        return new_warehouse
    except SQLAlchemyError: 
        db.rollback()
        raise HTTPException(status_code=500,detail="lỗi không xác định")


def get_warehouse(warehouse_id : int, db: Session):
    warehouse = db.query(Warehouse).filter(Warehouse.id == warehouse_id).first()
    if not warehouse:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="NOT FOUND")
    return warehouse

def get_package(package_id : int, db: Session):
    package = db.query(Package).filter(Package.id == package_id).first()
    if not package:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="NOT FOUND")
    return package

def update_package_by_id(package_id : int, package : PackageUpdate, db: Session):
    db_package = get_package(package_id, db)
    package_update = package.model_dump(exclude_unset= True)
    try:

        for key, value in package_update.items():
            setattr(db_package, key, value)

        db.commit() 
        db.refresh(db_package)
        return db_package
    except SQLAlchemyError: 
        db.rollback()
        raise HTTPException(status_code=500,detail="lỗi không xác định")


def get_waybill(waybill_id : int, db: Session):
    waybill = db.query(Waybill).filter(Waybill.id == waybill_id).first()
    if not waybill:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="NOT FOUND")
    return waybill

def delete_waybill(waybill_id: int, db: Session):
    db_waybill = get_waybill(waybill_id, db)
    try:
        db.delete(db_waybill)
        db.commit()
        return {
            "message": "Đã xóa vật lý vận đơn thành công"
        }
    except SQLAlchemyError: 
        db.rollback()
        raise HTTPException(status_code=500,detail="lỗi không xác định")