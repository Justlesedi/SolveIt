import random
import time

# Easy arithmetic questions

def generate_easy_question():
    random_num1 = random.randint(1, 100)
    random_num2 = random.randint(1, 100)
    
    question = f"{random_num1} + {random_num2}"
    answer = random_num1 + random_num2

    return question, answer

# Intermediate arithemetic questions

def generate_intermediate_question():
    random_num3 = random.randint(100, 200)
    random_num4 = random.randint(100, 200)

    operators = ["-", "+"]
    op = random.choice(operators)

    if op == "+":
        question = f"{random_num3} + {random_num4}"
        answer = random_num3 + random_num4

    elif op == "-":
        question = f"{random_num3} - {random_num4}"
        answer = random_num3 - random_num4

    return question, answer

# Hard arithmetic question

def generate_hard_question():
    random_num5 = random.randint(10,50)
    random_num6 = random.randint(10,50)

    operators = ["-", "+"]
    op = random.choice(operators)

    if op == "+":
        question = f"{random_num5} + {random_num6}"
        answer = random_num5 + random_num6

    elif op == "-":
        question = f"{random_num5} - {random_num6}"
        answer = random_num5 - random_num6

    return question, answer

def answer_with_timer(question, answer, time_limit=10):
    print(question)
    start_time = time.time()

    try:
        player_input = int(input(f"Enter your answer ({time_limit}s): "))
        elapsed_time = time.time() - start_time
        
        if elapsed_time > time_limit:
            print(f"Time's up! You took {elapsed_time:.1f}s")
            return False
        
        if player_input == answer:
            return True
        else:
            print(f"Wrong! Answer was {answer}")
            return False
    except ValueError:
        print("Invalid input")
        return False
    









          








    

