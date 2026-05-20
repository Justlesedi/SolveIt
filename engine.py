import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from math_system.arithmetic import generate_easy_question, generate_intermediate_question, generate_hard_question, answer_with_timer
from math_system.algebra import algebra_easy_question, algebra_intermediate_question, algebra_hard_question
from math_system.geometry import geometry_easy_question, geometry_intermediate_question, geometry_hard_question
from math_system.calculus import easy_calculus_question, intermediate_calculus_question, hard_calculus_question


from core.leaderboard import add_user_score, display_leaderboard
from core.scoring import update_score
from core.streaks import update_streak
from core.strikes import update_strikes


def play_game(username, difficulty, math_system):
    

    strikes = 0
    score = 0
    streak = 0

    while strikes < 3:

        if math_system == "1":
            if difficulty == "1":
                question, answer = generate_easy_question()

            elif difficulty == "2":
                question, answer = generate_intermediate_question()
    
            elif difficulty == "3":
                question, answer = generate_hard_question()
                correct = answer_with_timer(question, answer, time_limit=10)

        elif math_system == "2":
            if difficulty == "1":
                question, answer = algebra_easy_question()
            
            elif difficulty == "2":
                question, answer = algebra_intermediate_question()

            elif difficulty == "3":
                question, answer = algebra_hard_question()

        elif math_system == "3":
            if difficulty == "1":
                question, answer = geometry_easy_question()

            elif difficulty == "2":
                question, answer = geometry_intermediate_question()

            elif difficulty == "3":
                question, answer = geometry_hard_question()

        elif math_system == "4":
            if difficulty == "1":
                question, answer = easy_calculus_question()

            elif difficulty == "2":
                question, answer = intermediate_calculus_question()

            elif difficulty == "3":
                question, answer = hard_calculus_question()

        else:
            break

        print(question)
        player_input = int(input("Enter your answer: "))

        if player_input == answer:
            score += 1
            streak += 1

            print('Correct!')
            print(f"Current Streak: {streak}")
        else:
            score -= 1
            streak = 0
            strikes += 1

            print("Incorrect!")
            print(f"The correct answer was {answer}")
            print(f"Score: {score}")
            print(f"Current Streak: {streak}")

    print("GAME OVER!")
    print(f"Final Score: {score}")

    add_user_score(username, score)
    update_score(username, score)
    update_streak(username, streak)
    update_strikes(username, strikes)

    display_leaderboard()

