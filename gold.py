gold = 0

def gain(amount):
    global gold
    gold += amount
    print("You gained " + str(amount) + " gold. You now have " + str(gold) + " gold.")