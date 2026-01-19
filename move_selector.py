# move_selector.py

import random

def select_move(infos, blunder_chance, allow_random):
    """
    infos: engine analysis list (best first)
    """

    # High-rated behavior: deterministic
    if not allow_random:
        return infos[0]["pv"][0]

    # Occasional blunder (low ratings only)
    if random.random() < blunder_chance:
        return infos[-1]["pv"][0]

    # Weighted random among top moves
    weights = list(range(len(infos), 0, -1))
    chosen = random.choices(infos, weights=weights)[0]
    return chosen["pv"][0]
