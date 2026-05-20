import math
import random

def geometry_easy_question():
    #Rectangles
    shape_choice = random.randint(1, 3)

    if shape_choice == "1":
        length = random.randint(3, 15)
        width = random.randint(3, 15)

        question = f"What is the area of the rectangle with length: {length} and the width: {width}?"
        answer = {length} * {width}

    else:
        length = random.randint(3, 15)
        width = random.randint(3, 15)

        question = f"What is the perimeter of the rectangle with the length: {length} and the width: {width}?"
        answer = 2 * (length + width)

    return question, answer

def geometry_intermediate_question():
    #Cubes and Rectangular Prism

    shape_choice = random.randint(1, 2)

    if shape_choice == "1":
        side = random.randint(2, 10)

        question = f"What is the volume of a cube with a side length of {side}?"
        answer = {side} ** 3

    else:
        length = random.randint(2,10)
        width = random.randint(2,10)
        height = random.randint(2,10)

        question = f"What is the volume of a rectnagular prism with the length {length}, the width {width} and the height {height}?"
        answer = length * width * height

    return question, answer

def geometry_hard_question():
    #Circles and Angles

    question_type = random.randint(1, 2)

    if question_type == "1":
        angle1 = random.randint(20, 80)
        angle2 = random.randint(20, 80)
        
        question = f"A triangle has angles {angle1}° and {angle2}°. What is the third angle?"
        answer = 180 - angle2 - angle1

    else:
        diameter = random.randint(4, 20)

        question = f"A circle has a diameter {diameter}. What is the radius?"
        answer = round(diameter / 2)

    return question, answer




    
