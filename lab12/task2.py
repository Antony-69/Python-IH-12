#Створити свій клас RatioNum раціональних чисел, який вміє
#виконувати базові математичні операції з раціональними числами та відображати їх в терміналі.
# Він повинен містити наступні властивості і методи:
# Властивості:
# Num - значення чисельника;
# Den - значення знаменника;
# Методи:
# get_num, get_den - Отримати значення чисельника та знаменника відповідно.
# set_num, set_den – встановити нові значення чисельника та знаменника відповідно.
# Add(RatioNum1, RatioNum2) – який додає два раціональні числа, що містяться в об’єктах RatioNum1 та RatioNum2.
# Sub (RatioNum1, RatioNum2) – який віднімає два раціональні числа, що містяться в об’єктах RatioNum1 та RatioNum2.
# Mult (RatioNum1, RatioNum2) – який множить два раціональні числа, що містяться в об’єктах RatioNum1 та RatioNum2.
# Reduce – допоміжний приватний метод, який служить для скорочення дробів.
# Примітка. Після арифметичних операцій дріб повинен бути скорочений (reduce) автоматично.

import math


class RatioNum:
    def __init__(self, num: int = 0, den: int = 1):
        if not isinstance(num, int) or not isinstance(den, int):
            raise Exception("Numerator and denominator must be integers")
        if den == 0:
            raise ZeroDivisionError("Denominator can not be zero")

        self.Num = num
        self.Den = den
        self.__reduce()

#Methods
    #getters
    def get_num(self) -> int:
        return self.Num

    def get_den(self) -> int:
        return self.Den
    #setters
    def set_num(self, num: int) -> None:
        if not isinstance(num, int):
            raise Exception("Numerator must be an integer.")
        self.Num = num
        self.__reduce()

    def set_den(self, den: int) -> None:
        if not isinstance(den, int):
            raise Exception("Denominator must be an integer.")
        if den == 0:
            raise ZeroDivisionError("Denominator can not be zero.")
        self.Den = den
        self.__reduce()

    #reduce
    def __reduce(self) -> None:
        if self.Num == 0:
            self.Den = 1
            return

        #den- => num- & den+
        if self.Den < 0:
            self.Num = -self.Num
            self.Den = -self.Den

        divisor = math.gcd(abs(self.Num), abs(self.Den))
        self.Num //= divisor
        self.Den //= divisor

    #a/b + c/d = (a*d + b*c) / (b*d)
    @staticmethod
    def Add(ratio_num1: "RatioNum", ratio_num2: "RatioNum") -> "RatioNum":
        new_num = ratio_num1.Num * ratio_num2.Den + ratio_num2.Num * ratio_num1.Den
        new_den = ratio_num1.Den * ratio_num2.Den
        return RatioNum(new_num, new_den)

    #a/b - c/d = (a*d - b*c) / (b*d)
    @staticmethod
    def Sub(ratio_num1: "RatioNum", ratio_num2: "RatioNum") -> "RatioNum":
        new_num = ratio_num1.Num * ratio_num2.Den - ratio_num2.Num * ratio_num1.Den
        new_den = ratio_num1.Den * ratio_num2.Den
        return RatioNum(new_num, new_den)

    #a/b * c/d = (a*c) / (b*d)
    @staticmethod
    def Mult(ratio_num1: "RatioNum", ratio_num2: "RatioNum") -> "RatioNum":
        new_num = ratio_num1.Num * ratio_num2.Num
        new_den = ratio_num1.Den * ratio_num2.Den
        return RatioNum(new_num, new_den)

    def __str__(self) -> str:
        if self.Den == 1:
            return f"{self.Num}"
        return f"{self.Num}/{self.Den}"

    def show(self) -> None:
        print(f"{self} (Num={self.Num}, Den={self.Den})")


if __name__ == "__main__":
    r1 = input("Enter the first rational number (format: numerator/denominator): ")
    r1_num, r1_den = map(int, r1.split("/"))
    r1 = RatioNum(r1_num, r1_den)
    r2 = input("Enter the second rational number (format: numerator/denominator): ")
    r2_num, r2_den = map(int, r2.split("/"))
    r2 = RatioNum(r2_num, r2_den)

    print("Initial numbers:")
    r1.show()
    r2.show()

    print("\nArithmetic operations:")
    sum_res = RatioNum.Add(r1, r2)
    print(f"Add ({r1} + {r2}) = {sum_res}")

    sub_res = RatioNum.Sub(r1, r2)
    print(f"Sub ({r1} - {r2}) = {sub_res}")

    mult_res = RatioNum.Mult(r1, r2)
    print(f"Mult ({r1} * {r2}) = {mult_res}")

    print("\nChecking getters and setters:")
    print("r1 numerator:", r1.get_num(), "denominator:", r1.get_den())
    r1.set_num(4)
    r1.set_den(8)
    print("After set_num(4) and set_den(8), automatically reduced to:", r1)