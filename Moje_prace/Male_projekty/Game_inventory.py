owned_games = []
choice = 0

print('')

print("Enter the names of the video games you own (type 'end' to finish).")

while True:

    game = input("Enter the name of the video game:").lower()

    if game == "end":
        break

    if game in owned_games:
        print("You already own this game!")
    else:
        owned_games.append(game)

print('')

print("=== GAME INVENTORY ===")

print('')

print("Your games:", owned_games)

print('')

print("1. Add a game")
print("2. Remove a game")
print("3. Show games")
print("4. Sort games alphabetically")
print("5. Count the number of games")
print("6. Reverse the order of games")
print("7. Exit the program")

print('')

while choice != 7:
    choice = int(input("Choose an option using its number:"))

    if choice == 1:
        game = input("Enter the name of the video game:").lower()

        if game in owned_games:
            print("You already own this game!")
        else:
            owned_games.append(game)

    elif choice == 2:
        game = input("Enter the name of the video game:").lower()

        if game in owned_games:
            owned_games.remove(game)
        else:
            print("You don't own this game!")

    elif choice == 3:
        print("Your games:", owned_games)

    elif choice == 4:
        owned_games.sort()
        print("Sorted games:", owned_games)

    elif choice == 5:
        print("Number of games:", len(owned_games))

    elif choice == 6:
        owned_games.reverse()
        print("Reversed games:", owned_games)

    else:
        if choice not in (1, 2, 3, 4, 5, 6, 7):
            print("Enter a valid number!")

    print('')