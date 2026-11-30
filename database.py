
import json
import os

FILE_NAME = "high_scores.json"


def load_data():
    if not os.path.exists(FILE_NAME):
        return {}

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, FileNotFoundError):
        return {}


def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)


def get_high_score(username, game):
    data = load_data()

    return data.get(username, {}).get(game, 0)


def save_score(username, game, score):
    data = load_data()

    if username not in data:
        data[username] = {}

    old_score = data[username].get(game, 0)

    if score > old_score:
        data[username][game] = score
        save_data(data)
        return True

    return False


def get_leaderboard(game):
    data = load_data()

    leaderboard = []

    for username, games in data.items():
        score = games.get(game, 0)
        if score > 0:
            leaderboard.append((username, score))

    leaderboard.sort(key=lambda x: x[1], reverse=True)

    return leaderboard[:5]
