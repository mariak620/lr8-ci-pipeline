import math
import os


def final_price(amount: int) -> int:
    if amount <= 0:
        raise ValueError("Сумма заказа должна быть больше нуля")
    if amount >= 5000:
        return math.floor(amount * 0.95)
    return amount
    