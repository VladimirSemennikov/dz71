"""Задание 1: Тестирование исключений
Создайте функцию, которая делит одно число на другое,
и напишите тесты, которые проверяют, что функция правильно
обрабатывает деление на ноль.
"""
def divide(a, b):
    if b == 0:
        raise ValueError("Деление на 0!")
    return a / b

"""
Задание 2: Тестирование класса
Создайте класс Calculator, который реализует базовые операции 
(сложение, вычитание, умножение и деление). Напишите тесты для 
проверки корректности работы этих операций.
"""
class Calculator:
    def add(self, a, b):
        return a + b

    def substract(self, a, b):
        return a - b

    def multy(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Нельзя делить на 0 !")
        return a / b

    def is_even(self, n):
        return n % 2 == 0

"""
Задание 3: Тестирование класса с состоянием
Создайте класс BankAccount, который позволяет делать депозит и снятие 
средств. Напишите тесты для проверки работы методов и состояния счета.
"""
class BankAccount:
    def __init__(self, balance = 0):
        self.balance = balance

    def deposit(self, money):
        self.balance += money
        return self.balance

    def withdraw(self, money):
        if money > 0:
            if money <= self.balance:
                self.balance -= money
            else:
                raise ValueError("Недостаточно средств на счете")
        return self.balance

    def get_balance(self):
        return self.balance
"""
Задание 4: Наследование и полиморфизм
Создайте базовый класс Shape с методом area, а затем создайте два 
производных класса: Rectangle и Circle. Напишите тесты для проверки вычисления площади.
"""
from math import pi
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return pi * self.radius ** 2


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height
"""
Задание 5: Параметризованные тесты
Создайте функцию, которая проверяет, является ли число четным, и 
напишите параметризованные тесты для проверки различных значений."""

def is_even(n):
    return n % 2 == 0