from pydantic import BaseModel,Field
from typing import Literal
class Ticket(BaseModel):
     customer_name :str =Field(min_length=1),
     title:str =Field(min_length=1),
     description: str=Field(min_length=5),
     priority: Literal["HIGH","LOW","MEDIUM"]
     status: str=Field(default= "OPEN")
     
