from sqlalchemy import Column, Integer, String,Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Warehouse(Base):
    __tablename__ = "warehouses"

    id = Column(Integer, primary_key= True, autoincrement= True)
    warehouse_name = Column(String(100), nullable= False)
    location = Column(String(100), nullable= False)

    packages = relationship("Package", back_populates="warehouses")

class Package(Base):
    __tablename__ = "packages"

    id = Column(Integer, primary_key= True, autoincrement= True)
    package_code = Column(String(100), nullable= False, unique= True)
    weight = Column(Float, nullable= False)
    warehouse_id = Column(Integer, ForeignKey("warehouses.id"), nullable= False)

    warehouses = relationship("Warehouse", back_populates="packages")
    waybills = relationship("Waybill", back_populates= "packages", uselist= False)

class Waybill(Base):
    __tablename__ = "waybills"

    id = Column(Integer, primary_key= True, autoincrement= True)
    tracking_number = Column(String(100), nullable= False, unique= True)
    shipping_status = Column(String(100), nullable= False)
    package_id = Column(Integer, ForeignKey("packages.id"), nullable= False, unique= True)

    packages = relationship("Package", back_populates="waybills")