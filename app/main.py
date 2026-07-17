from fastapi import FastAPI, Depends , status
from database import Base,engine,get_db
from sqlalchemy.orm import Session
import schemas
import services
app = FastAPI()
Base.metadata.create_all(bind=engine)

@app.post('/warehouses',status_code=status.HTTP_201_CREATED)
def create_warehouse(warehouse: schemas.WarehouseCreate, db : Session = Depends(get_db)):
    return services.create_warehouse(db=db,warehouse=warehouse,)

@app.get("/warehouses/{warehouse_id}",response_model=schemas.WarehouseDetailResponse, status_code=status.HTTP_200_OK)
def get_warehouse(warehouse_id: int, db : Session = Depends(get_db)):
    return services.get_warehouse(db=db,warehouse_id=warehouse_id)

@app.patch("/packages/{package_id}", status_code= status.HTTP_200_OK)
def update_package(package_id : int, package : schemas.PackageUpdate, db: Session = Depends(get_db)):
    return services.update_package_by_id(package_id, package, db)

@app.delete("/waybills/{waybill_id}", status_code=status.HTTP_200_OK)
def delete_waybill(waybill_id: int, db: Session = Depends(get_db)):
    return services.delete_waybill(db=db, waybill_id=waybill_id)