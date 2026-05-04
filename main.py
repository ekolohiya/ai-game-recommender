from fastapi import FastAPI, Query
import json

from recommender import recommend_games
from system_checker import can_run_game
from similar_games import find_similar_games

app = FastAPI()

with open("games.json", "r", encoding="utf-8") as f:
    games = json.load(f)


@app.get("/")
def home():
    return {"message": "Game Advisor API працює"}


@app.get("/recommend")
def recommend(
    genre: str,
    ram: int = Query(..., ge=0),
    cpu: int = Query(..., ge=0),
    gpu: int = Query(..., ge=0)
):
    result = recommend_games(games, genre, ram, cpu, gpu)

    if not result:
        return {"message": "Немає підходящих ігор"}

    return {
        "recommendations": result[:3],
        "total_found": len(result)
    }


@app.get("/can-run")
def can_run(
    game_name: str,
    ram: int = Query(..., ge=0),
    cpu: int = Query(..., ge=0),
    gpu: int = Query(..., ge=0)
):
    for game in games:
        if game["name"].lower() == game_name.lower():
            result = can_run_game(game, ram, cpu, gpu)
            return {
                "game": game["name"],
                "result": result
            }

    return {"error": "Гру не знайдено"}


@app.get("/similar")
def similar(game_name: str):
    try:
        result = find_similar_games(games, game_name)
        return {
            "game": game_name,
            "similar_games": result
        }
    except StopIteration:
        return {"error": "Гру не знайдено"}