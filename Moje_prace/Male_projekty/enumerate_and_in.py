animals = ["Dog", "Cat", "Bunny", "Snake", "Horse"]
for index, animal in enumerate(animals):
    print(index, animal)

print("===============================")

points = 0
questions = ["How much is 2 + 2?", "How much is 5 * 3?", "How much is 10 - 4?"]
correct_answers = ["4", "15", "6"]

for index, question in enumerate(questions):
    answer = input(question)
    if answer == correct_answers[index]:
        points = points + 1

print("===============================")

ovoce = ["jablko", "banán", "hruška", "jahoda"]
oblibene_ovoce = input("Jaké je tvoje oblíbené ovoce?")

if oblibene_ovoce in ovoce:
    print("Tohle ovoce zraovna máme.")
else:
    print("Tohle ovoce nemáme.")

print("===============================")

cisla = [5, 10, 15, 20, 25, 30]

input_cisla = int(input("Zadej jakékoliv číslo:"))

if input_cisla in cisla:
    print("Číslo bylo nalezeno.")
else:
    print("Číslo nebylo nalezeno")

print("===============================")