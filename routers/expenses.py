from fastapi import APIRouter, Path, HTTPException
from typing import List
from schemas import ExpenseIn, ExpenseOut, TotalsResponse
import uuid

router = APIRouter()

data = {
    "total_salary": 5000.00
}

expenses: List[ExpenseOut] = []

@router.post("/expense", response_model=ExpenseOut)
def create_expense(expense: ExpenseIn):
    new_expense = ExpenseOut(
        expense_id=uuid.uuid4(),
        name=expense.name,
        amount=expense.amount,
        category=expense.category,
        date=expense.date
    )
    expenses.append(new_expense)
    return new_expense


@router.get("/expenses/", response_model=List[ExpenseOut])
def get_expenses():
    return expenses


@router.get("/expenses/month/{year}/{month}/", response_model=List[ExpenseOut])
def get_expenses_by_month(
    year: int = Path(..., ge=2000, le=2100, description="Year"),
    month: int = Path(..., ge=1, le=12, description="Month")
):
    filtered_expenses = [
        expense for expense in expenses
        if expense.date.year == year and expense.date.month == month
    ]

    if not filtered_expenses:
        raise HTTPException(status_code=404, detail="No expenses found")

    return filtered_expenses


@router.get("/totals/", response_model=TotalsResponse)
def get_totals():
    total_expenses = sum(expense.amount for expense in expenses)
    remaining_amount = data["total_salary"] - total_expenses

    return {
        "total_salary": data["total_salary"],
        "total_expense": total_expenses,
        "remaining_amount": remaining_amount
    }