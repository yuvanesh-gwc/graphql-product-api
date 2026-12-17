from typing import Optional
from pydantic import BaseModel, Field
from enum import Enum


class ProductCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    price: float = Field(gt=0)
    stock: int = Field(default=0, ge=0)
    category: Optional[str] = Field(default=None, max_length=50)


class ProductOut(ProductCreate):
    id: int

class Priority(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"


class Status(str, Enum):
    open = "open"
    in_progress = "in_progress"
    closed = "closed"


class TicketCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: Optional[str] = Field(default=None, max_length=500)
    priority: Priority = Priority.medium
    status: Status = Status.open


class TicketOut(TicketCreate):
    id: int