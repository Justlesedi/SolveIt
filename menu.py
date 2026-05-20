def main_menu():
    print("\n=== SOLVEIT ===")
    print("1. Start Game")
    print("2. View Leaderboard")
    print("3. View your Stats")
    print("4. Exit")

    choice = input("\nEnter choice (1-4): ")
    return choice

def difficulty_menu():
    print("\n=== SELECT DIFFICULTY ===")
    print("1. Easy")
    print("2. Intermediate")
    print("3. Hard")

    choice = input("\nEnter your choice (1-3): ")
    return choice

def math_system_menu():
    print("\n=== SELECT MATH TOPIC ===")
    print("1. Arithmetic")
    print("2. Algebra")
    print("3. Geometry")
    print("4. Calculus")

    choice = input("\nEnter your choice (1-4): ")
    return choice