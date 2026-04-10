
from data import fish_data
from state import player
from ui import (
                show_inventory,
                show_goodbye,
                show_welcome,
                show_invalid_choice,
                show_menu_and_get_choice)
from modes import sell_fish, fishing_mode

show_welcome()
while True:
    player_choice = show_menu_and_get_choice(player)
    if player_choice == '1':
        fishing_mode(player, fish_data)

    elif player_choice == '2':
        show_inventory(player)

    elif player_choice == '3':
        sell_fish(player,fish_data)

    elif player_choice == '4':
        show_goodbye()
        break
    else:
        show_invalid_choice()