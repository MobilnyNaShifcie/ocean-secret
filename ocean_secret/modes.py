from commands import sell_fish_logic
from commands import fishing, add_fish_to_inventory
from commands import FISHING_COOLDOWN
import time

def sell_fish(player, fish_data):
    amount = 0

    if not player['inventory']:
        print("Inventory is empty!")
        return
    fish = input("Which fish do you want to sell? ")

    while True:
        try:
            amount = int(input("how many do you want to sell? "))
        except ValueError:
            print("That doesn't look like a number...")
            continue

        if amount <= 0:
            print("Even the ocean expects at least one fish!")
            continue
        break

    if fish not in fish_data:
        print("That fish does not exist!")
        return
    price = fish_data[fish]['price']

    success, message, gold_earned = sell_fish_logic(player, fish, amount, price)
    if not success:
        print(message)
        return
    print(f"You sold {amount}x {fish} for {gold_earned}")

def fishing_mode(player, fish_data):
    current_time = time.time()
    if current_time < player['cooldowns']['fishing']:
        time_left = player['cooldowns']['fishing'] - current_time
        print(f"You need to wait {int(time_left)}s before fishing again.")

    else:
        caught_fish = fishing(fish_data)
        add_fish_to_inventory(player, caught_fish)

        player['cooldowns']['fishing'] = current_time + FISHING_COOLDOWN
        print(f"Nice! You caught a {caught_fish}")
        print()


















    print("you dont have that many fish")

