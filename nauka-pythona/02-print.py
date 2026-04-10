player_name_one = input("Imię pierwszego gracza: ")
player_name_two = input("Imię drugiego gracza: ")

player_one_score = 0
player_two_score = 0
player_Choice = ['papier', 'kamień', 'nożyce']

while player_one_score != 3 and player_two_score != 3:
    # Sprawdzenie poprawności wyboru gracza 1
    while True:
        player_one = input(player_name_one + " podaj swój wybór: ").lower()
        if player_one in player_Choice:
            break
        print("Niedozwolona opcja! Spróbuj ponownie.")

    # Sprawdzenie poprawności wyboru gracza 2
    while True:
        player_two = input(player_name_two + " podaj swój wybór: ").lower()
        if player_two in player_Choice:
            break
        print("Niedozwolona opcja! Spróbuj ponownie.")

    # Sprawdzenie kto wygrał rundę
    if player_one == player_two:
        print("Remis!")
    elif (player_one == 'papier' and player_two == 'kamień') \
            or (player_one == 'kamień' and player_two == 'nożyce') \
            or (player_one == 'nożyce' and player_two == 'papier'):
        print("Wygrał: " + player_name_one)
        player_one_score += 1
    else:
        print("Wygrał: " + player_name_two)
        player_two_score += 1

    print("Wynik: " + player_name_one + " " + str(player_one_score) + " - " + player_name_two + " " + str(
        player_two_score))

# Ogłoszenie zwycięzcy całej gry
if player_one_score == 3:
    print("Całą grę wygrał " + player_name_one)
else:
    print("Całą grę wygrał " + player_name_two)