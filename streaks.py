import json
import os

streaks_file = "user_streaks.json"

def load_streaks():
    try:
        with open(streaks_file, 'r') as f:
            content = f.read()
            if content.strip():
                return json.loads(content)
    except FileNotFoundError:
        pass
    return []

def save_streaks(data):
    with open(streaks_file, 'w') as f:
        json.dump(data, f, indent=4)

def update_streak(username, current_streak):
    streaks = load_streaks()
    
    user_exists = False
    for user in streaks:
        if user['username'] == username:
            user['best_streak'] = max(user['best_streak'], current_streak)
            user_exists = True
            break
    
    if not user_exists:
        streaks.append({'username': username, 'best_streak': current_streak})
    
    save_streaks(streaks)