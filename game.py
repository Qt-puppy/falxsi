# game.py

import json
import time
import chess

from lichess_api import stream_game, make_move
from engine import Engine
from time_manager import compute_time
from config import BOT_NAME
from skill import skill_params
from move_selector import select_move


ENGINE_PATH = "engine/stockfish/stockfish-android-armv8"
TARGET_RATING = 1400


def play_game(game_id: str):
    board = chess.Board()

    params = skill_params(TARGET_RATING)
    engine = Engine(ENGINE_PATH, depth=params["depth"])

    bot_id = BOT_NAME.lower()
    is_white = None

    last_move_count = -1
    move_in_flight = False   # 🔑 CRITICAL FOR DOCKER / PROD

    try:
        for event in stream_game(game_id):
            data = json.loads(event)

            # ---------------- GAME INIT ----------------
            if data["type"] == "gameFull":
                white_id = data["white"]["id"].lower()
                black_id = data["black"]["id"].lower()

                if white_id == bot_id:
                    is_white = True
                    print(f"[{game_id}] Bot is WHITE")

                    # Force first move
                    time.sleep(0.2)
                    infos = engine.analyse(
                        board,
                        time_limit=0.5,
                        multipv=params["top_n"]
                    )
                    move = select_move(
                        infos,
                        params["blunder_chance"],
                        params["allow_random"]
                    )

                    make_move(game_id, move.uci())
                    move_in_flight = True
                    last_move_count = 1

                elif black_id == bot_id:
                    is_white = False
                    print(f"[{game_id}] Bot is BLACK")

                else:
                    print(f"[{game_id}] Bot not part of this game")
                    return

            # ---------------- GAME STATE ----------------
            elif data["type"] == "gameState":
                if is_white is None:
                    continue

                moves = data["moves"].split()

                # 🔑 Lichess acknowledged our move
                if move_in_flight:
                    move_in_flight = False

                # ignore duplicate states
                if len(moves) <= last_move_count:
                    continue

                last_move_count = len(moves)

                board.reset()
                for m in moves:
                    board.push_uci(m)

                # only move on OUR turn
                if (board.turn == chess.WHITE and not is_white) or \
                   (board.turn == chess.BLACK and is_white):
                    continue

                think_time = compute_time(
                    data["wtime"],
                    data["btime"],
                    board
                )

                infos = engine.analyse(
                    board,
                    time_limit=think_time,
                    multipv=params["top_n"]
                )

                move = select_move(
    infos,
    params["blunder_chance"],
    params["allow_random"]
)

                print(f"[{game_id}] Playing move: {move.uci()}")
                make_move(game_id, move.uci())
                move_in_flight = True

    finally:
        engine.quit()
        print(f"[{game_id}] Engine closed")
