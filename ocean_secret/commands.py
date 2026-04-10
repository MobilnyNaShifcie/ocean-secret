import random
FISHING_COOLDOWN = 10

def fishing(fish_data):
    fishes = list(fish_data.keys())
    chance = []
    for fish in fish_data:
        chance.append(fish_data[fish]['chance'])

    selected_fish = random.choices(fishes, chance, k=1)
    return selected_fish[0]

def add_fish_to_inventory(player,selected_fish):
    inv = player['inventory']

    if selected_fish in inv:
        inv[selected_fish] += 1
    else:
        inv[selected_fish] = 1

def sell_fish_logic(player,fish,amount, price):
    inventory = player['inventory']

    if not inventory:
        return False, "Inventory is empty!", 0

    if fish not in inventory:
        return False, "You don't have that fish!", 0

    if amount <= 0:
        return False, "Even the ocean expects at least one fish!", 0

    if inventory[fish] < amount:
        return False, "you dont have that many fish", 0

    gold_earned = price * amount
    player['currencies']['gold'] += gold_earned
    inventory[fish] -= amount

    if inventory[fish] == 0:
            del inventory[fish]
    return True, None, gold_earned

