# Concession stand program
from collections import Counter

menu = {"pizza": 3.00,
        "nachos": 4.50,
        "popcorn": 6.00,
        "fries": 2.50,
        "chips": 1.00,
        "pretzel": 3.50,
        "soda": 3.00,
        "lemonade": 4.25}

cart = []
total = 0

print("Welcome to the Concession stand\nPlease take a look at the menu")
print("------MENU------")
for key, value in menu.items():
    print(f"{key:10}: ${value:.2f}")
print("----------------")

while True:
    choice = input("\nWhat would you like to order? ('q' to quit) : ").lower().strip()
    if choice == "q":
        break
    elif choice in menu:
        cart.append(choice)
        print(f"Added {choice} to cart")
    else:
        print("Wrong! the item is not on the menu")

print("\nHere is the check")
print("------CHECK-----")
for choices in cart:
    price = menu.get(choices)
    print(f"{choices:10}: ${price:.2f}")
    total += price

print(f"\ntotal = ${total:.2f}")
print("----------------")

