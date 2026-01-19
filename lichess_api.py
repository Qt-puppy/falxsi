# lichess_api.py

import requests
from config import BASE_URL, HEADERS

def stream_events():
    url = f"{BASE_URL}/api/stream/event"
    with requests.get(url, headers=HEADERS, stream=True) as r:
        for line in r.iter_lines():
            if line:
                yield line.decode("utf-8")

def accept_challenge(challenge_id):
    url = f"{BASE_URL}/api/challenge/{challenge_id}/accept"
    requests.post(url, headers=HEADERS)

def decline_challenge(challenge_id):
    url = f"{BASE_URL}/api/challenge/{challenge_id}/decline"
    requests.post(url, headers=HEADERS)

def stream_game(game_id):
    url = f"{BASE_URL}/api/bot/game/stream/{game_id}"
    with requests.get(url, headers=HEADERS, stream=True) as r:
        for line in r.iter_lines():
            if line:
                yield line.decode("utf-8")

def make_move(game_id, move):
    url = f"{BASE_URL}/api/bot/game/{game_id}/move/{move}"
    requests.post(url, headers=HEADERS)

def resign(game_id):
    url = f"{BASE_URL}/api/bot/game/{game_id}/resign"
    requests.post(url, headers=HEADERS)
