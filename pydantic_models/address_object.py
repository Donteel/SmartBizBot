# from typing import Optional
#
# from pydantic import BaseModel, Field
#
#
# class OrderModel(BaseModel):
#
#     user_id: Optional[int] = Field(None, alias='user telegram id')
#     city: Optional[str] = Field(None, alias="user's city of residence")
#     street: Optional[str] = Field(None, alias="user's street")
#     number: Optional[str] = Field(None, alias="user's building number")
#     apt: Optional[str] = Field(None, alias="user's apt number")