
import random

while True:
    user = input("pick r,s,p for the game :")
    choice = ["r", "p", "s"]
    ai = random.choice(choice)
    print(f"you have selected this {user}")
    print(f"ai choice {ai}")

    if (user == "r" and ai == "s") or (user == "s" and ai == "p") or (user == "p" and ai == "r"):
        print(f"you win by {user}")
    elif user == ai:
        print("it was a draw")
    else:
        print("you lose to ai  try again to win")
