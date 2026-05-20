import math
import random


def algebra_easy_question():
    a = random.randint(1, 5)
    b = random.randint(1, 10)
    c = random.randint(1, 20)

    question = f"Solve for x: {a}x + {b} = {c}"
    answer = int(round((c - b) / a))

    return question, answer


def algebra_intermediate_question():
    r1 = random.randint(1, 10)
    r2 = random.randint(1, 10)

    a = 1
    b = -(r1 + r2)
    c = r1 * r2

    question = f"Solve for x: {a}x² + {b}x +{c} = 0"
    answer = f"{r1} and {r2}"

    return question, answer

def algebra_hard_question():
    r1 = random.randint(1, 15)
    r2 = random.randint(1, 15)

    a = random.randint(1, 3)
    b = -(r1 + r2) * a
    c = r1 * r2 * a

    question = f"Solve for x: {a}x² + {b}x + {c} = 0"
    answer = f"{r1}, {r2}"

    return question, answer

