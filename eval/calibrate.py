# eval/calibrate.py

from skill import skill_params

def adjust_rating(current_rating, win_rate):
    if win_rate > 0.55:
        return current_rating + 50
    elif win_rate < 0.45:
        return current_rating - 50
    return current_rating
