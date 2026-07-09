from models import MenuItem
from database import get_db
from schema import MenuModels
from respone import response
from fastapi import status

from sqlalchemy.orm import Session

def get_menu(db:Session):
    return db.query(MenuItem).all()

def create_item_menu(db:Session,menu):
    new_item = MenuItem(**menu.model_dump())

    db.add(new_item)
    db.commit()
    db.refresh(new_item)

    return new_item

def get_item_menu(db:Session,item_id):
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()

    if not item:
        return response(
            status_code= 404,
            message= "Menu item not found",
            error= "Not Found",
            data= None,
            path= f"/menu-items/{item_id}",
        )
    
    return item

def update_item(db:Session,item_id:int,item_update:MenuModels):
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if not item:
        return response(
            status_code= 404,
            message= "Menu item not found",
            error= "Not Found",
            data= None,
            path= f"/menu-items/{item_id}",
        )
    
    for key,value in item_update.model_dump().items():
        setattr(item,key,value)

    db.commit()
    db.refresh(item)
    
    return response(
        status_code= 200,
        message= "Cập nhật món ăn thành công",
        error= None,
        data= {
            "id": item.id, 
            **item_update.model_dump()},
        path= f"/menu-items/{item_id}",
    )

def delete_item(db:Session,item_id):
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if not item:
        return response(
            status_code= 404,
            message= "Menu item not found",
            error= "Not Found",
            data= None,
            path= f"/menu-items/{item_id}",
        )
    
    db.delete(item)
    db.commit()
    return response(
        status_code= 200,
        message= "Xóa món ăn thành công",
        error= None,
        data= None,
        path= f"/menu-items/{item_id}",
    )