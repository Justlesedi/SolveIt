import math
import random

def easy_calculus_question():
    a = random.randint(1, 10)
    n = random.randint(2, 10)

    question = f"Find the derivative of f(x) = {a}x^{n}"
    answer = a * n

    return question, answer

def intermediate_calculus_question():
    n = random.randint(1, 4)
    coefficient = n + 1
    a = coefficient * random.randint(1, 5)

    answer_coeff = a // coefficient
    question = f"Find the antiderivative of f(x) = {a}x^{n}. What is the coefficient of x^{coefficient}?"
    answer = answer_coeff

    return question, answer

def hard_calculus_question():
    a = random.randint(1, 3)
    b = random.randint(1, 5)
    n = random.randint(2, 4)

    question = f"Find the derivative of f(x) = ({a}x + {b})^{n} at x=0"
    answer = n * a * (b ** (n - 1))

    return question, answer

