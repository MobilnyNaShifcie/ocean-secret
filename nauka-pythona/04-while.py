

# while True:
#     player_age = input("Czy masz 18 lat? ")
#     if player_age == 'Tak'.lower():
#         break

# while True:
#     numbers =(int(input("Podaj liczbę od 1 do 10: ")))
#     if numbers < 1 or numbers > 10:
#         print("Zła liczba")
#     else:
#         print("Dobra liczba")
#         break

# while True:
#     password = input("podaj hasło: ")
#     if password == 'python123':
#         break
#     else:
#         print("Błędne hasło")


# while True:
#     user_choice = int(input("podaj parzystą liczbę: "))
#     if user_choice % 2 == 0:
#         print("ta liczba jest parzysta")
#         break
#     else:
#         print("błędna liczba!")
# while True:
#     user_choice = int(input("Podaj liczbę większą od 100: "))
#     if user_choice <= 100:
#         print("nieprawidłowa liczba!")
#     else:
#         print("prawidłowa liczba!")
#         break



while True:
    print("[1] - Dodawanie")
    print("[2] - Odejmowanie")
    print('[3] - Mnożenie')
    print('[4] - Dzielenie')
    print("[5] - Wyjście")
    user_choice = input("Wybierz opcję: ")
    if user_choice == '5':
        print("Wyszedłeś z kalkulatora")
        break
    if user_choice in ['1', '2', '3', '4']:
        try:
            a = float(input("podaj pierwszą liczbę: "))
            b = float(input("podaj drugą liczbę: "))
        except ValueError:
            print("podaj liczbę!")
            continue

        if user_choice == '1':
            print("Wybrałeś Dodawanie")
            print("Wynik: ", a + b)
        elif user_choice == '2':
            print("Wybrałeś Odejmowanie")
            print("Wynik: ", a - b)
        elif user_choice == '3':
            print("Wybrałeś Mnożenie")
            print("Wynik: ", a * b)
        elif user_choice == '4':
            print("Wybrałeś Dzielenie")
            if b == 0:
                print("Nie można dzielić przez 0")
            else:
                print("Wynik: ", a / b)
    else:
        print("Nieprawidłowa opcja!")

