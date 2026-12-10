list_players = ["Маша", "Петя", "Саша", "Оля", "Кирилл", "Коля"]

n = len(list_players)
half = n // 2

team1 = list_players[0:half]
team2 = list_players[half:n]

print(team1)
print(team2)
