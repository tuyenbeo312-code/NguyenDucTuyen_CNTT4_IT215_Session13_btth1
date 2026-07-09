from sqlalchemy.orm import Session
from schemas import MenuCreate, MenuUpdate
from models import MenuItem


def add_menu(new_menu: MenuCreate, db: Session):
    lst = db.query(MenuItem).filter(MenuItem.dish_code == new_menu.dish_code).first()
    if lst is None:
        new_obj = MenuItem(
            dish_code=new_menu.dish_code,
            dish_name=new_menu.dish_name,
            calorie_count=new_menu.calorie_count,
            price=new_menu.price,
        )
        try:
            db.add(new_obj)
            db.commit()
            db.refresh(new_obj)
            return new_obj
        except Exception:
            db.rollback()
            raise
    return -1


def get_all(db: Session):
    return db.query(MenuItem).all()


def get_id(item_id: int, db: Session):
    return db.query(MenuItem).filter(MenuItem.id == item_id).first()


def delete_menu_id(item_id: int, db: Session):
    lst = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if lst:
        try:
            db.delete(lst)
            db.commit()
            return lst
        except Exception:
            db.rollback()
            raise
    return None


def update_menu_id(item_id: int, new_menu_update: MenuUpdate, db: Session):
    lst = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if lst is None:
        return None
    data = new_menu_update.model_dump(exclude_unset=True)
    for key, value in data.items():
        setattr(lst, key, value)
    try:
        db.commit()
        db.refresh(lst)
        return lst
    except Exception:
        db.rollback()
        raise