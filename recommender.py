def recommend_games(games, preferred_genre, user_ram, user_cpu, user_gpu):
    recommended_games = []

    for game in games:
        score = 0

        if game['genre'].lower() == preferred_genre.lower():
            score += 5

        if user_ram >= game['min_ram']:
            score += 2

        if user_cpu >= game['min_cpu']:
            score += 2

        if user_gpu >= game['min_gpu']:
            score += 2

        if score > 0:
            recommended_games.append({
                "name": game['name'],
                "genre": game['genre'],
                "rating": game['rating'],
                "score": score
            })

    recommended_games = sorted(recommended_games, key=lambda x: x['score'], reverse=True)

    return recommended_games