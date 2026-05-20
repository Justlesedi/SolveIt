import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from UI.menu import main_menu, difficulty_menu, math_system_menu
from core.leaderboard import add_user_score, display_leaderboard
from core.scoring import load_scoring
from core.streaks import load_streaks
from core.strikes import load_strikes

def run_game(username, difficulty, math_system):
    
    from core.engine import play_game
    play_game(username, difficulty, math_system)

def show_user_stats(username):
    
    print(f"\n=== STATS FOR {username.upper()} ===")
    scores = load_scoring()
    streaks = load_streaks()
    strike_data = load_strikes()
    
    for user in scores:
        if user['username'] == username:
            print(f"Total Score: {user['total_score']}")
            print(f"Games Played: {user['games_played']}")
    
    for user in streaks:
        if user['username'] == username:
            print(f"Best Streak: {user['best_streak']}")
    
    for user in strike_data:
        if user['username'] == username:
            print(f"Total Strikes: {user['total_strikes']}")

def main():
    username = input("Enter your username: ")
    
    while True:
        choice = main_menu()
        
        if choice == "1":
            math = math_system_menu()
            difficulty = difficulty_menu()
            run_game(username, difficulty, math)
        
        elif choice == "2":
            display_leaderboard()
        
        elif choice == "3":
            show_user_stats(username)
        
        elif choice == "4":
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice, try again")

if __name__ == "__main__":
    main()
