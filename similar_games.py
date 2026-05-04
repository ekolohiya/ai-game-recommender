from sentence_transformers import SentenceTransformer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')


def get_game_description(game: dict) -> str:
    desc = game.get("description", "")
    return f"{game['name']} {game['genre']} {desc} rating {game.get('rating', '')}".strip()


def find_similar_games_ml(games, game_name: str, top_k: int = 3):
    game_name_lower = game_name.lower()

    target_game = next((g for g in games if g["name"].lower() == game_name_lower), None)
    if not target_game:
        raise ValueError("Гру не знайдено")

    descriptions = [get_game_description(game) for game in games]
    embeddings = model.encode(descriptions, convert_to_numpy=True)

    idx = next(i for i, g in enumerate(games) if g["name"].lower() == game_name_lower)

    similarities = cosine_similarity([embeddings[idx]], embeddings)[0]
    similar_indices = np.argsort(similarities)[::-1][1:top_k + 1]

    result = []
    for i in similar_indices:
        result.append({
            "name": games[i]["name"],
            "genre": games[i]["genre"],
            "rating": games[i].get("rating"),
            "similarity_score": round(float(similarities[i]), 3)
        })

    return result