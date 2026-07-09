from fastapi import FastAPI, status, Depends
from database import Base, engine, get_db
from sqlalchemy.orm import Session
from schemas import (
    MenuCreate,
    ApiResponseCreate,
    ApiResponseGet,
    ApiResponseGetId,
    MenuUpdate,
)
from models import MenuItem
from menu_service import add_menu, get_all, get_id, delete_menu_id, update_menu_id
from fastapi.requests import Request
from datetime import datetime

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.post(
    "/menu-items", status_code=status.HTTP_201_CREATED, response_model=ApiResponseCreate
)
def create_menu(request: Request, new_menu: MenuCreate, db: Session = Depends(get_db)):
    check = add_menu(new_menu, db)
    if check == -1:
        return {
            "statusCode": 400,
            "message": "Không được trùng code",
            "error": "bị trùng",
            "data": None,
            "path": request.url.path,
            "timestamp": datetime.now().isoformat(),
        }
    return {
        "statusCode": 201,
        "message": "Thêm menu thành công",
        "error": None,
        "data": check,
        "path": request.url.path,
        "timestamp": datetime.now().isoformat(),
    }


@app.get("/menu-items", status_code=status.HTTP_200_OK, response_model=ApiResponseGet)
def get_all_menu(request: Request, db: Session = Depends(get_db)):
    lst = get_all(db)
    return {
        "statusCode": 200,
        "message": "Lấy danh sách món ăn thành công",
        "error": None,
        "data": lst,
        "path": request.url.path,
        "timestamp": datetime.now().isoformat(),
    }


@app.get(
    "/menu-items/{item_id}",
    status_code=status.HTTP_200_OK,
    response_model=ApiResponseGetId,
)
def get_menu_id(request: Request, item_id: int, db: Session = Depends(get_db)):
    lst_id = get_id(item_id, db)
    if not lst_id:
        return {
            "statusCode": 404,
            "message": "Menu item not found",
            "error": "Not Found",
            "data": None,
            "path": request.url.path,
            "timestamp": datetime.now().isoformat(),
        }
    return {
        "statusCode": 200,
        "message": "Lấy danh sách theo id thành công",
        "error": None,
        "data": lst_id,
        "path": request.url.path,
        "timestamp": datetime.now().isoformat(),
    }


@app.delete(
    "/menu-items/{item_id}",
    status_code=status.HTTP_200_OK,
    response_model=ApiResponseGetId,
)
def delete_menu(request: Request, item_id: int, db: Session = Depends(get_db)):
    lst_id = delete_menu_id(item_id, db)
    if not lst_id:
        return {
            "statusCode": 404,
            "message": "Menu item not found",
            "error": "Not Found",
            "data": None,
            "path": request.url.path,
            "timestamp": datetime.now().isoformat(),
        }
    return {
        "statusCode": 200,
        "message": "Xóa món ăn thành công",
        "error": None,
        "data": None,
        "path": request.url.path,
        "timestamp": datetime.now().isoformat(),
    }


@app.put(
    "/menu-items/{item_id}",
    status_code=status.HTTP_200_OK,
    response_model=ApiResponseGetId,
)
def update_menu(
    request: Request,
    item_id: int,
    new_menu_update: MenuUpdate,
    db: Session = Depends(get_db),
):
    lst_id = update_menu_id(item_id, new_menu_update, db)
    if not lst_id:
        return {
            "statusCode": 404,
            "message": "Menu item not found",
            "error": "Not Found",
            "data": None,
            "path": request.url.path,
            "timestamp": datetime.now().isoformat(),
        }
    return {
        "statusCode": 200,
        "message": "cập nhật món ăn thành công",
        "error": None,
        "data": lst_id,
        "path": request.url.path,
        "timestamp": datetime.now().isoformat(),
    }
