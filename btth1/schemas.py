from pydantic import BaseModel, ConfigDict, Field
from typing import Optional, Literal


class MenuCreate(BaseModel):
    dish_code: str = Field(..., min_length=1)
    dish_name: str = Field(..., min_length=1)
    calorie_count: int = Field(..., gt=0)
    price: float = Field(..., gt=0)


class MenuResponse(BaseModel):
    id: int
    dish_code: str
    dish_name: str
    calorie_count: int
    price: float
    status: str
    model_config = ConfigDict(from_attributes=True)


class ApiResponseCreate(BaseModel):
    statusCode: int
    message: str
    error: Optional[str] = None
    data: Optional[MenuResponse] = None
    path: str
    timestamp: str


class ApiResponseGet(BaseModel):
    statusCode: int
    message: str
    error: Optional[str] = None
    data: Optional[list[MenuResponse]] = None
    path: str
    timestamp: str


class ApiResponseGetId(BaseModel):
    statusCode: int
    message: str
    error: Optional[str] = None
    data: Optional[MenuResponse] = None
    path: str
    timestamp: str


class MenuUpdate(BaseModel):
    dish_code: Optional[str] = None
    dish_name: Optional[str] = None
    calorie_count: Optional[int] = Field(None, gt=0)
    price: Optional[float] = Field(None, gt=0)
    status: Optional[Literal["AVAILABLE", "OUT_OF_STOCK"]] = None
