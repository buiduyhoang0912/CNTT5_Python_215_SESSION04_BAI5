from fastapi import FastAPI, HTTPException 
from typing import Optional
from pydantic import BaseModel, Field

app = FastAPI(
    title="Xử lý đăng ký học viên ",
    version="1.0.0"
)

students = [
    {
        "ten": "Nguyen Van A",
        "email": "vana@gmail.com",
        "age": 20,
        "course": "python",
        "phone": "0987654321",
        "note": "Muon hoc lop buoi toi"
    }
]

class stdcreate(BaseModel):
    ten : Optional[str] = Field(default=None)
    email : Optional[str] = Field(default=None)
    age : int = Field() 
    course : str = Field()
    phone : str = Field()
    note : Optional[str] = Field(default=None)

@app.post("/students", status_code=201)
def them(student : stdcreate):
    stdata = student.dict()
    
    if stdata["ten"] is None or stdata["ten"].strip() == "":
        raise HTTPException(
            status_code=400, 
            detail="Khong duoc de ten trong")
    if len(stdata["ten"].strip()) < 3:
        raise HTTPException(
            status_code=400, 
            detail="Ho ten phai dai hon 3 ki tu")
        
    if stdata["email"] is None or stdata["email"].strip() == "":
        raise HTTPException(
            status_code=400, 
            etail="Email khong duoc de trong")
    
    a = stdata["email"]
    if "@" not in a or "." not in a:
        raise HTTPException(
            status_code=400, 
            detail="Email khong dung dinh dang")
        
    for i in students:
        if i["email"] == a:
            raise HTTPException(
                status_code=400, 
                detail="Email da ton tai")

    if stdata["age"] < 15 or stdata["age"] > 60:
        raise HTTPException(
            status_code=400, 
            detail="Tuoi phai tu 15 den 60 tuoi")

    sdt = stdata["phone"]
    if len(sdt) < 10 or len(sdt) > 11:
        raise HTTPException(
            status_code=400, 
            detail="So dien thoai phai co tu 10 den 11 so")
    if not sdt.isdigit():
        raise HTTPException(
            status_code=400, 
            detail="So dien thoai chi duoc chua chu so")

    if stdata["note"] is not None and len(stdata["note"]) > 200:
        raise HTTPException(
            status_code=400, 
            detail="Ghi chu khong duoc vuot qua 200 ky tu")

    stdata["ten"] = " ".join(stdata["ten"].strip().split()).title()
    stdata["course"] = stdata["course"].strip().lower()

    students.append(stdata)
    return {
        "message" : "Them hoc vien thanh cong",
        "data" : stdata
    }
    
@app.get("/them")
def xem_danh_sach():
    return students
