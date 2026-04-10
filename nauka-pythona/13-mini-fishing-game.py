import random
import time
print("Welcome to Ocean’s Secret!")
fish_data = {'Boot':{'chance': 80,'price': 1},
             'Cod':{'chance': 60, 'price': 10},
             'Salmon':{'chance': 40,'price': 15},
             'Tuna':{'chance': 30,'price': 35},
             'Shark':{'chance': 20,'price': 80},
          'Pufferfish':{'chance': 15,'price': 100},
             'Tropical Fish':{'chance':10,'price': 160},
             'Golden Fish':{'chance':3,'price': 400}}

player = {'inventory':{},'currencies':{'gold': 0 },'cooldowns': {'fishing': 0}}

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

def sell_fish(player,fish_data):

    if not  player['inventory']:
        print("Inventory is empty!")
        return
    fish = input("Which fish do you want to sell? ")
    if fish  not in player['inventory']:
        print("You don't have that fish!")
        return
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

    if player['inventory'][fish] < amount:
        print("you dont have that many fish")
        return
    gold_earned = fish_data[fish]['price'] * amount
    player['currencies']['gold'] += gold_earned
    player['inventory'][fish] -= amount
    if player['inventory'][fish] == 0:
            del player['inventory'][fish]
    print(f"You sold {amount}x {fish} for {gold_earned}")

def show_menu():
    print("====== Player Status ======")
    print(f"Gold: {player['currencies']['gold']}")
    print("---------------------------")
    print("1. Fish                    ")
    print("2. Inventory               ")
    print("3. Sell Fish               ")
    print("4. Exit                    ")
    print("---------------------------")

while True:
    show_menu()
    player_choice = input("Your Choice: ")
    if player_choice == '1':
        current_time = time.time()
        if current_time < player['cooldowns']['fishing']:
            time_left = player['cooldowns']['fishing'] - current_time
            print(f"You need to wait {int(time_left)}s before fishing again.")

        else:
            caught_fish = fishing(fish_data)
            add_fish_to_inventory(player, caught_fish)

            player['cooldowns']['fishing'] = current_time + 10
            print(f"Nice! You caught a {caught_fish}")
            print()

    elif player_choice == '2':
        print("======= Your Inventory =======")
        if not player['inventory']:
            print("Your inventory is empty!")
        else:
            for fish, amount in player['inventory'].items():
                print(f"{fish} x{amount}")

    elif player_choice == '3':
        sell_fish(player,fish_data)


    elif player_choice == '4':
        print("Thanks for playing Ocean’s Secret!")
        break
    else:
        print("Invalid choice. Try again.")








