def can_run_game(game, user_ram, user_cpu, user_gpu):
    status = True
    details = []

    if user_ram < game["min_ram"]:
        status = False
        details.append(f"недостатньо оперативної пам'яті (потрібно {game['min_ram']} ГБ)")

    if user_cpu < game["min_cpu"]:
        status = False
        details.append(f"заслабкий процесор (потрібно {game['min_cpu']} ядер/потоків)")

    if user_gpu < game["min_gpu"]:
        status = False
        details.append(f"заслабка відеокарта (потрібно {game['min_gpu']} ГБ відеопам'яті)")

    if status:
        return "Гра піде на вашому ПК"

    return "Гра не піде: " + ", ".join(details)