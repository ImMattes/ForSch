t_score = 0

players = [
    ["Peter", 150],
    ["Anna", 230],
    ["Thomas", 120]
]

c_players = players.copy()

players.append(["Jacob", 190])

highest = players[0]

for player in players:
    print("Name:", player[0])
    print("Score:", player[1])
    t_score = t_score + player[1]

print("Total score:", t_score)

for player in players:
    if player[1] > highest[1]:
        highest = player

print("Player with the highest score:", highest[0], "-", highest[1])

print(type(players))
print(type(players[0]))
print(type(players[0][0]))
print(type(players[0][1]))

print(players)
print(c_players)