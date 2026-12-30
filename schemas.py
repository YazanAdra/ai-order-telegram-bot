from pydantic import BaseModel, Field


class OrderData(BaseModel):
    customer_name: str = Field(min_length=2)
    product: str = Field(min_length=2)
    quantity: int = Field(gt=0)
    address: str = Field(min_length=3)
    order_type: str = "عادي"