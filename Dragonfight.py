from Shop import swordbuff, bowbuff 
from gold import gold, gain
import random

def fight():
    weapon = input("What weapon do you choose to fight with? (sword/bow) ")
    if weapon == "sword":
        print("You swing your sword at the dragon.")
        sucessful = random.randint(0, 1)
        if sucessful == 1:
            damage = 10 + swordbuff
            print("You hit the dragon for " + str(damage) + " damage.")
            dragonhealth -= damage
        else:
            print("You missed the dragon. The dragon hits you for 20 damage.")
            playerhealth -= 20
    elif weapon == "bow":
        print("You shoot an arrow at the dragon.")
        sucessful = random.randint(0, 1)
        if sucessful == 1:
            damage = 5 + bowbuff
            print("You hit the dragon for " + str(damage) + " damage.")
            dragonhealth -= damage
        else:
            print("You missed the dragon. The dragon hits you for 20 damage.")
            playerhealth -= 20
    if dragonhealth <= 0:
        print("You defeated the dragon! You gain 100 gold.")
        gain(100)
    elif playerhealth <= 0:
        print("You were defeated by the dragon. You lose all your gold.")
        gain(-gold)  # Assuming gain function can handle negative values to lose gold
def run():
    print("You choose to run. The dragon is chasing you.")
    print("You are slower than the dragon. You need to fight or drop the gold.")
    decision = input("What do you choose to do? (fight/drop) ")
    if decision == "fight":
        fight()
    elif decision == "drop":
        print("You drop all your gold. The dragon is satisfied and leaves you alone.")
        gain(-gold)  # Assuming gain function can handle negative values to lose gold

def maindragon():
    dragonhealth = 300
    playerhealth = 100
    sworddamage = 10 + swordbuff
    bowdamage = 5 + bowbuff
    print("You enter the dragon's den. The dragon is sleeping.")
    print("You have " + str(gold) + " gold.")
    print("You choose to take some gold from the dragon.")
    print("The dragon wakes up and sees you stealing its gold. It is angry.")
    action = input("What do you want to do? (fight/run) ")
    if action == "fight":
        fight()
    elif action == "run":
        run()