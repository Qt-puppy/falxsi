# time_manager.py

def compute_time(wtime, btime, board):
    remaining = wtime if board.turn else btime
    remaining /= 1000  # ms → seconds

    # basic heuristic
    if remaining > 60:
        return 1.0
    elif remaining > 20:
        return 0.5
    else:
        return 0.1
