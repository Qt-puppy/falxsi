# eval/evaluate_game.py

import chess
import chess.pgn
import chess.engine

ENGINE_PATH = "engine/stockfish/stockfish-macos-m1-apple-silicon"

def evaluate_pgn(pgn_path):
    engine = chess.engine.SimpleEngine.popen_uci(ENGINE_PATH)
    game = chess.pgn.read_game(open(pgn_path))

    board = game.board()
    total_loss = 0
    blunders = 0
    moves = 0

    for move in game.mainline_moves():
        info_best = engine.analyse(board, chess.engine.Limit(depth=12))
        best_eval = info_best["score"].pov(board.turn).score(mate_score=10000)

        board.push(move)

        info_played = engine.analyse(board, chess.engine.Limit(depth=12))
        played_eval = info_played["score"].pov(not board.turn).score(mate_score=10000)

        if best_eval is not None and played_eval is not None:
            loss = best_eval - played_eval
            total_loss += abs(loss)
            moves += 1

            if abs(loss) > 300:
                blunders += 1

    engine.quit()

    return {
        "acpl": total_loss / max(1, moves),
        "blunders": blunders,
        "moves": moves
    }
