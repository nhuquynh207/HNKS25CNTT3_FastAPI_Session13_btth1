from pydantic import BaseModel

class MenuModels(BaseModel):
    dish_code:str
    dish_name:str
    calorie_count:int
    price:float
    status:str

