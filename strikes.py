import json
import os

strikes_file = "user_strikes.json"

def load_strikes():
    try:
        with open(strikes_file, 'r') as f:
            content = f.read()
            if content.strip():
                return json.loads(content)
    except FileNotFoundError:
        pass
    return []

def save_strikes(data):
    with open(strikes_file, 'w') as f:
        json.dump(data, f, indent=4)

def update_strikes(username, strikes):
    strikes_data = load_strikes()
    
    user_exists = False
    for user in strikes_data:
        if user['username'] == username:
            user['total_strikes'] += strikes
            user_exists = True
            break
    
    if not user_exists:
        strikes_data.append({'username': username, 'total_strikes': strikes})
    
    save_strikes(strikes_data)
    