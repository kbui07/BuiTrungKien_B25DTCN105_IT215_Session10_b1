# STT | Hành vi lỗi trong code hiện tại   | Hậu quả đối với Database MySQL           | Cách khắc phục                     
# 1   | Thiếu db.commit()                 | Dữ liệu không được lưu vào bảng products | Thêm db.commit() sau db.add() 
# 2   | Không đóng Session(db.close())    | Kết nối MySQL không được giải phóng      | Thêm db.close()                

from fastapi import FastAPI, status
from database import engine, get_db
from models import Base
from schemas import ProductCreate
from UserService import create_product

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/products", status_code=status.HTTP_201_CREATED)
def add_product(product: ProductCreate):
    db = get_db()
    return create_product(db, product)
