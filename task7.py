players = [
    ("Aria", 88, True),
    ("Kael", 95, False),
    ("Zane", 91, True),
    ("Mira", 76, True),
    ("Lyra", 99, True),
    ("Dax", 84, True)
]

active_players = [p for p in players if p[2]]

sorted_players = sorted(active_players, key=lambda p: p[1], reverse=True)

result = [
    f"Rank {i}: {username} ({score})"
    for i, (username, score, active) in enumerate(sorted_players[:3], start=1)
]

print(result)