from gold import gold
swordbuff = 0
bowbuff = 0

def buy():
    weapon = input("For which weapon do you want to buy? (sword/bow) ")
    if weapon == "sword":
        upgrade = int(input("Enter damage to buff"))
        cost = upgrade * 10
        print("The cost of the upgrade is " + str(cost) + " gold.")
        confirm = input("Do you want to buy this upgrade? (yes/no) ")
        if gold < cost:
            print("You don't have enough gold to buy this upgrade.")
            return
        if confirm == "yes":
            gold -= cost
            swordbuff += upgrade
            print("Your sword damage is now " + str(10 + swordbuff))
    elif weapon == "bow":
        upgrade = int(input("Enter damage to buff"))
        cost = upgrade * 10
        print("The cost of the upgrade is " + str(cost) + " gold.")
        if gold < cost:
            print("You don't have enough gold to buy this upgrade.")
            return
        confirm = input("Do you want to buy this upgrade? (yes/no) ")
        if confirm == "yes":
            gold -= cost
            bowbuff += upgrade
            print("Your bow damage is now " + str(5 + bowbuff))