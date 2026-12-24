import re
from collections.abc import Callable


def generate_numbers(text: str):
    # Число вважається валідним, якщо воно:
    #   - має дробову частину (цифри, крапка, цифри);
    #   - не "прилипло" до тексту зліва: перед ним пробіл або початок рядка;
    #   - не "прилипло" до тексту справа: після нього пробіл, розділовий знак
    #     (наприклад, крапка в кінці речення) або кінець рядка.
    pattern = r"(?<!\S)\d+\.\d+(?=[\s.,;:!?]|$)"

    for match in re.finditer(pattern, text):
        # yield віддає числа по одному, без створення зайвого списку в пам'яті
        yield float(match.group())


def sum_profit(text: str, func: Callable) -> float:
    # func - функція-генератор, яку передають ззовні (тут це generate_numbers)
    return sum(func(text))


text = "20.12 or 20.2and 12.28 . 333. and 2.9 or 0.2 and 2 or4.4 and 5.5."

total_income = sum_profit(text, generate_numbers)
print(f"Загальна сума: {total_income}")
