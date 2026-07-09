from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from schema import MenuModels
import services

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.post("/menu-items")
def create_menu_item(menu: MenuModels, db: Session = Depends(get_db)):
    return services.create_item_menu(db, menu)


@app.get("/menu-items")
def get_all_menu_items(db: Session = Depends(get_db)):
    return services.get_menu(db)


@app.get("/menu-items/{item_id}")
def get_menu_item(item_id: int, db: Session = Depends(get_db)):
    return services.get_item_menu(db, item_id)


@app.put("/menu-items/{item_id}")
def update_menu_item(
    item_id: int,
    menu: MenuModels,
    db: Session = Depends(get_db)
):
    return services.update_item(db, item_id, menu)


@app.delete("/menu-items/{item_id}")
def delete_menu_item(item_id: int, db: Session = Depends(get_db)):
    return services.delete_item(db, item_id)