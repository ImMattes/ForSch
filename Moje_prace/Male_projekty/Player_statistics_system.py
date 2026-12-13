players = [
    ["Peter", 150],
    ["Anna", 230],
    ["Thomas", 120],
    ["Jacob", 190]
]

def show_players(players):
    for player in players:
        print(player)

def total_score(players):
    t_score = 0
    for player in players:
        t_score = t_score + player[1]
    return t_score

def highest_player(players):
    h_player = players[0]
    for player in players:
        if player[1] > h_player[1]:
            h_player = player
    return h_player

def add_player(players, name, score = 100):
    players.append([name, score])
    return players

def average_score(players):
        return total_score(players) / len(players)

print("Default list of players:")
show_players(players)
print('')

print(f"Total score of all players (default list): {total_score(players)}")
print('')

print(f"Player with the highest score: {highest_player(players)}")
print('')

print(f"Now adding a new player to the list... {add_player(players, 'Mattes')}")
print('')

print(f"average score of all players (with Mattes): {average_score(players)}")