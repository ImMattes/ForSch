names = ["Peter", "Thomas", "Clara"]

names.insert(1, "Anna")

print(names)

print("======================")

animals = ["dog", "cat"]
new_animals = ["rabbit", "snake", "horse"]

animals.extend(new_animals)
print(animals)

print("======================")

games = ["Minecraft", "Terraria", "Roblox", "Portal", "Subnautica"]

games.remove("Roblox")

last_item = games.pop(1)

print(games)
print(last_item) # it depends which one you mean there but I guess you meant the one I was supposed to save.

print("======================")

shopping = ["milk", "bread", "cheese", "apples", "butter"]

print("Here is the shopping list:", shopping)

 
question_1 = input("If you want to remove anything just write what (or write 'nothing'):")
question_2 = input("If you want to add anything write what (or write 'nothing'):")

if question_1 == "nothing":

    if question_1 not in shopping:
        print("Cannot remove an item that is not in the list.")

    elif question_1 in shopping:
        shopping.remove(question_1)


if question_2 != 'nothing':
    shopping.append(question_2)

print(shopping)