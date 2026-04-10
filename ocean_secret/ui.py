
def show_menu(player):
    print("====== Player Status ======")
    print(f"Gold: {player['currencies']['gold']}")
    print("---------------------------")
    print("1. Fish                    ")
    print("2. Inventory               ")
    print("3. Sell Fish               ")
    print("4. Exit                    ")
    print("---------------------------")

def show_menu_and_get_choice(player):
    show_menu(player)
    return input("Your Choice: ")


def show_inventory(player):
    print("======= Your Inventory =======")
    if not player['inventory']:
        print("Your inventory is empty!")
    else:
        for fish, amount in player['inventory'].items():
            print(f"{fish} x{amount}")

def show_welcome():
    print("Welcome to Ocean’s Secret!")

def show_goodbye():
    print("Thanks for playing Ocean’s Secret!")

def show_invalid_choice():
    print("Invalid choice. Try again.")
