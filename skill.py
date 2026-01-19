# skill.py

def skill_params(rating: int):
    """
    Rating-calibrated parameters.
    High ratings rely on depth, not randomness.
    """

    if rating < 1000:
        return {
            "depth": 4,
            "top_n": 8,
            "blunder_chance": 0.30,
            "allow_random": True,
        }

    elif rating < 1400:
        return {
            "depth": 6,
            "top_n": 5,
            "blunder_chance": 0.18,
            "allow_random": True,
        }

    elif rating < 1800:
        return {
            "depth": 8,
            "top_n": 3,
            "blunder_chance": 0.07,
            "allow_random": True,
        }

    elif rating < 2100:
        return {
            "depth": 12,
            "top_n": 1,          # 🔑 no sampling
            "blunder_chance": 0.0,
            "allow_random": False,
        }

    else:  # 2100+
        return {
            "depth": 14,
            "top_n": 1,
            "blunder_chance": 0.0,
            "allow_random": False,
        }
