# dashboard.py

from fastapi import FastAPI

app = FastAPI()

BOT_STATUS = {
    "target_rating": 1400,
    "games_played": 0,
    "win_rate": 0.0,
}

@app.get("/")
def status():
    return BOT_STATUS
