"""
Python Programming Course - Week 1 Solutions
Assignments (1-3) and Practice Questions (1-5).
Run:  python week1_solutions.py
"""
import math


# ---------------- ASSIGNMENTS ----------------

# Assignment 1: Temperature Converter
def celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32


def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9


def temperature_converter():
    print("1. Celsius -> Fahrenheit")
    print("2. Fahrenheit -> Celsius")
    choice = input("Choose (1/2): ").strip()
    if choice == "1":
        c = float(input("Enter temperature in Celsius: "))
        print(f"{c}°C = {celsius_to_fahrenheit(c):.2f}°F")
    elif choice == "2":
        f = float(input("Enter temperature in Fahrenheit: "))
        print(f"{f}°F = {fahrenheit_to_celsius(f):.2f}°C")
    else:
        print("Invalid choice.")


# Assignment 2: Student Grade Calculator
def calculate_average(marks):
    return sum(marks) / len(marks)


def assign_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    return "F"


def student_grade_calculator():
    n = int(input("Number of subjects: "))
    marks = []
    for i in range(1, n + 1):
        while True:
            m = float(input(f"Enter marks for subject {i} (0-100): "))
            if 0 <= m <= 100:
                marks.append(m)
                break
            print("Marks must be between 0 and 100.")
    avg = calculate_average(marks)
    print(f"Total: {sum(marks)}  Average: {avg:.2f}  Grade: {assign_grade(avg)}")


# Assignment 3: Even/Odd & Prime Number Checker
def is_even(n):
    return n % 2 == 0


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


def even_odd_prime_checker():
    n = int(input("Enter a number: "))
    print(f"{n} is {'Even' if is_even(n) else 'Odd'}")
    print(f"{n} is {'a Prime' if is_prime(n) else 'not a Prime'} number")


# ---------------- PRACTICE QUESTIONS ----------------

# Q1: Area of a circle
def circle_area():
    r = float(input("Enter radius: "))
    print(f"Area of circle = {math.pi * r ** 2:.2f}")


# Q2: Even or odd
def even_or_odd():
    n = int(input("Enter a number: "))
    print("Even" if n % 2 == 0 else "Odd")


# Q3: Factorial using recursion
def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n in (0, 1):
        return 1
    return n * factorial(n - 1)


def factorial_program():
    n = int(input("Enter a number: "))
    print(f"{n}! = {factorial(n)}")


# Q4: Count vowels and consonants
def count_vowels_consonants(text):
    vowels = consonants = 0
    for ch in text.lower():
        if ch.isalpha():
            if ch in "aeiou":
                vowels += 1
            else:
                consonants += 1
    return vowels, consonants


def vowel_consonant_program():
    s = input("Enter a string: ")
    v, c = count_vowels_consonants(s)
    print(f"Vowels: {v}, Consonants: {c}")


# Q5: Fibonacci up to n terms
def fibonacci(n):
    seq = []
    a, b = 0, 1
    for _ in range(n):
        seq.append(a)
        a, b = b, a + b
    return seq


def fibonacci_program():
    n = int(input("Enter number of terms: "))
    print(*fibonacci(n))


# ---------------- MENU ----------------
PROGRAMS = {
    "1": ("Assignment 1: Temperature Converter", temperature_converter),
    "2": ("Assignment 2: Student Grade Calculator", student_grade_calculator),
    "3": ("Assignment 3: Even/Odd & Prime Checker", even_odd_prime_checker),
    "4": ("Practice 1: Area of a Circle", circle_area),
    "5": ("Practice 2: Even or Odd", even_or_odd),
    "6": ("Practice 3: Factorial (Recursion)", factorial_program),
    "7": ("Practice 4: Count Vowels & Consonants", vowel_consonant_program),
    "8": ("Practice 5: Fibonacci Sequence", fibonacci_program),
}


def main():
    while True:
        print("\n===== WEEK 1 SOLUTIONS =====")
        for key, (title, _) in PROGRAMS.items():
            print(f"{key}. {title}")
        print("0. Exit")
        choice = input("Select: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        if choice in PROGRAMS:
            try:
                PROGRAMS[choice][1]()
            except ValueError as e:
                print("Invalid input:", e)
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
