from pydantic import BaseModel
import uuid
from datetime import date

class ExpenseIn(BaseModel):
    name:str
    amount:float
    category:str
    date:date
    
class ExpenseOut(BaseModel):
    expense_id:uuid.UUID
    name:str
    amount:float
    category:str

class TotalsResponse(BaseModel):
    total_expense:float
    total_salary:float
    remaining_amount:float    
   

    