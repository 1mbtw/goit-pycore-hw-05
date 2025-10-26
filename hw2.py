import re
from typing import Callable

# Функція шукає всі дійсні числа у тексті і повертає їх як генератор
def generator_numbers(text: str):
    pattern = r'(?<!\S)\d+(?:\.\d+)?(?!\S)'
    for match in re.finditer(pattern, text):
        yield float(match.group())


# Функція отримує текст і генератор, підсумовує всі знайдені числа
def sum_profit(text: str, func: Callable):
    total = 0.0
    for num in func(text):
        total += num
    return round(total, 2)


if __name__ == "__main__":
    text = ("Загальний дохід працівника складається з декількох частин: "
            "1000.01 як основний дохід, доповнений додатковими надходженнями "
            "27.45 і 324.00 доларів.")
    
    total_income = sum_profit(text, generator_numbers)
    print(f"Загальний дохід: {total_income}")
