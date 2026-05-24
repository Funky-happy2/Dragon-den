from Shop import buy, swordbuff, bowbuff
from gold import gold, gain
import random
from Dragonfight import fight, maindragon, run, main

def main():
    dragonhealth = 300
    playerhealth = 100
    sworddamage = 10 + swordbuff
    bowdamage = 5 + bowbuff

    print("Welcome to the Dragon Den!")
    print("You have " + str(gold) + " gold.")
    print("Your sword damage is " + str(sworddamage) + " and your bow damage is " + str(bowdamage) + ".")

    while True:
        action = input("What do you want to do? Enter the den, buy upgrades or exit")
        if action == "enter the den":
            maindragon()
        elif action == "buy upgrades":
            buy()
        elif action == "exit":
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    main()