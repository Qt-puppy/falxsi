# bot.py

import json
from lichess_api import stream_events, accept_challenge
from game import play_game
import threading

def main():
    print("Bot started. Waiting for events...")

    for event in stream_events():
        data = json.loads(event)

        if data["type"] == "challenge":
            challenge = data["challenge"]
            print("Accepting challenge from:", challenge["challenger"]["name"])
            accept_challenge(challenge["id"])

        elif data["type"] == "gameStart":
            game_id = data["game"]["id"]
            print("Game started:", game_id)

            t = threading.Thread(target=play_game, args=(game_id,))
            t.start()

if __name__ == "__main__":
    main()
