import json
import os

leaderboard_file = "leaderboard.json"

def load_leaderboard():
    try:
        with open(leaderboard_file, 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_leaderboard(data):
    with open(leaderboard_file, 'w') as f:
        json.dump(data, f, indent=4)

def add_user_score(username, score):
    leaderboard = load_leaderboard()

    user_exists = False
    for user in leaderboard:
        if user['username'] == username:
            user['score'] = max(user['score'], score)
            user_exists = True
            break
    
    if not user_exists:
        leaderboard.append({'username': username, 'score': score})
    
    save_leaderboard(leaderboard)

def get_leaderboard(limit=10):
    leaderboard = load_leaderboard()
    sorted_board = sorted(leaderboard, key=lambda x: x['score'], reverse=True)
    return sorted_board[:limit]

def display_leaderboard():
    board = get_leaderboard()
    print("\n=== LEADERBOARD ===")
    for i, user in enumerate(board, 1):
        print(f"{i}. {user['username']} - {user['score']} points")
    print()
