animals = [
    ["Rabbits", 30],
    ["Foxes", 8],
    ["Deer", 15]
]

season = 0
vegetation = 60
weather = ""
options = ["good weather", "drought", "cold winter"]


def apply_weather():
    global season, vegetation, weather

    weather = input("Choose a weather between Good weather/Drought/Cold winter: ").strip().lower()
    season += 1

    if weather in options:
        if weather == options[0]:
            vegetation += 20
            animals[0][1] += 4
            animals[1][1] += 1
            animals[2][1] += 3
        elif weather == options[1]:
            vegetation -= 20
            animals[0][1] -= 5
            animals[1][1] -= 2
            animals[2][1] -= 4
        elif weather == options[2]:
            vegetation -= 10
            animals[0][1] -= 3
            animals[1][1] -= 2
            animals[2][1] -= 2
    else:
        print("Incorrect weather!")
        exit()

    if vegetation > 60:
        animals[0][1] += 1
        animals[2][1] += 1
    elif vegetation < 20:
        animals[0][1] -= 2
        animals[2][1] -= 2

    if animals[0][1] >= 25:
        animals[1][1] += 2
    elif animals[0][1] >= 10:
        animals[1][1] += 1
    else:
        animals[1][1] -= 2


def calculate_population():
    total = 0
    for animal in animals:
        total += animal[1]
    return total


def show_ecosystem(game_over_message=None):
    print('')
    print(f"=========== SEASON {season} ===========")
    print('')
    print("Weather:", weather)
    print('')
    print("Current ecosystem:")
    print('')

    for animal in animals:
        print(f"{animal[0]}: {animal[1]}")

    print('')
    print(f"Vegetation: {vegetation} / 100")
    print('')
    print(f"Total animal population: {calculate_population()}")
    print("Largest animal species:", *find_largest_species())
    print('')

    if game_over_message is None and season == 6:
        print("Ecosystem final status:", final_report())


def find_largest_species():
    largest_species = animals[0]
    for animal in animals:
        if animal[1] > largest_species[1]:
            largest_species = animal
    return largest_species


def update_ecosystem():
    global vegetation

    if vegetation < 0:
        vegetation = 0
        return "Game over! Vegetation is too unstable!"

    if vegetation > 100:
        vegetation = 100
        return "Game over! You didn't manage to keep your vegetation balanced!"

    for animal in animals:
        if animal[1] < 0:
            animal[1] = 0

        if animal[1] == 0:
            return f"Game over! All {animal[0].lower()} died!"

    return None


def final_report():
    population = calculate_population()

    if vegetation >= 50 and population >= 50:
        return "Healthy ecosystem"
    elif vegetation >= 20 and population >= 25:
        return "Unstable ecosystem"
    else:
        return "Critical ecosystem"


while season != 6:
    apply_weather()
    game_over_message = update_ecosystem()
    show_ecosystem(game_over_message)

    if game_over_message is not None:
        print(game_over_message)
        print('')
        print("Ecosystem final status:", final_report())
        break

#If you need help understanding the code, take a look at the `Project.md` file, where the code is explained in more detail.