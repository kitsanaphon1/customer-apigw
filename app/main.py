from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas, database

# สร้าง Table อัตโนมัติ
models.Base.metadata.create_all(bind=database.engine)

# ปรับแต่ง Swagger ตรงนี้
app = FastAPI(
    title="ERP Customer Service API",
    description="API สำหรับจัดการข้อมูลลูกค้าในระบบ ERP (เชื่อมต่อ Postgres 15)",
    version="1.0.0",
    contact={
        "name": "Chosy",
        "url": "http://192.168.2.180",
    }
)

# POST: สร้างลูกค้าใหม่
@app.post("/customers", 
          response_model=schemas.CustomerResponse,
          tags=["Customer Management"],
          summary="สร้างลูกค้าใหม่ลงในระบบ")
def create_customer(customer: schemas.CustomerCreate, db: Session = Depends(database.get_db)):
    """
    ใช้สำหรับเพิ่มข้อมูลลูกค้าใหม่:
    - **customer_code**: รหัสลูกค้า (ต้องไม่ซ้ำ)
    - **name**: ชื่อลูกค้า
    - **email**: อีเมล (ไม่บังคับ)
    """
    db_customer = models.Customer(**customer.model_dump())
    db.add(db_customer)
    db.commit()
    db.refresh(db_customer)
    return db_customer

# GET: ดึงข้อมูลลูกค้าทั้งหมด
@app.get("/customers", 
         response_model=list[schemas.CustomerResponse],
         tags=["Customer Management"],
         summary="ดึงรายการลูกค้าทั้งหมด")
def read_customers(db: Session = Depends(database.get_db)):
    return db.query(models.Customer).all()