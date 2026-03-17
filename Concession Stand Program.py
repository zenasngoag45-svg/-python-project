menu = {
    "popcorn": 5,
    "soda": 3,
    "chips": 4
}

total = 0

item = input("Enter food item: ")

if item in menu:
    total += menu[item]

print("Total:", total)
