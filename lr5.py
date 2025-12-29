
def add(a: float, b: float) -> float:
    """Сложение двух чисел."""
    return a + b

def is_even(number: int) -> bool:
    """Проверка, является ли число четным."""
    return number % 2 == 0

def reverse_string(text: str) -> str:
    """Разворот строки."""
    return text[::-1]

def find_max(numbers: list) -> float:
    """Поиск максимального значения в списке."""
    if not numbers:
        raise ValueError("Список не может быть пустым")
    return max(numbers)

def factorial(n: int) -> int:
    """Вычисление факториала числа."""
    if n < 0:
        raise ValueError("Факториал определен только для неотрицательных чисел")
    if n == 0:
        return 1
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def count_vowels(text: str) -> int:
    """Подсчет количества гласных букв в строке."""
    vowels = "aeiouаеёиоуыэюя"
    text_lower = text.lower()
    return sum(1 for char in text_lower if char in vowels)