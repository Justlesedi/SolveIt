import json
import os

scoring_file = "user_scoring.json"

def load_scoring():
    try:
        with open(scoring_file, 'r') as f:
            content = f.read()
            if content.strip():
                return json.loads(content)
    except FileNotFoundError:
        pass
    return []

def save_scoring(data):
    with open(scoring_file, 'w') as f:
        json.dump(data, f, indent=4)

def update_score(username, score):
    scores = load_scoring()
    
    user_exists = False
    for user in scores:
        if user['username'] == username:
            user['total_score'] += score
            user['games_played'] += 1
            user_exists = True
            break
    
    if not user_exists:
        scores.append({'username': username, 'total_score': score, 'games_played': 1})
    
    save_scoring(scores)