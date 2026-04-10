import random

player = {"nazwa": "Rycerz", "hp": 100, "max_hp": 100, "atak": 20, "ekwipunek": {
    "mikstura": 3}}
mikstura_leczenia = 40
monster = {"nazwa": "Smok", "hp": 80, "atak": 30}
print(f"{player['nazwa']} walczy ze {monster['nazwa']}iem")
print("[Atak] - 1")
print("[Leczenie] - 2")

def zadaj_obrazenia(hp, obrazenia, nazwa):
    los = random.randint(1, 100)
    if los <= 20:
        obrazenia = obrazenia *2
        print(f"{nazwa} zadał krytyczne obrażenia!")
    hp -= obrazenia
    if hp < 0:
        hp = 0
    return hp, obrazenia


def pokaz_hp(player, monster):
    print(f"{monster['nazwa']} ma {monster['hp']} hp")
    print(f"{player['nazwa']} ma {player['hp']} hp")

def pokaz_hp_gracza(player):
    print(f"HP:{player['hp']}/{player['max_hp']}")

def atak_gracza(player, monster):
    monster['hp'], dmg = zadaj_obrazenia(monster['hp'], player['atak'], player['nazwa'])
    print(f"{player['nazwa']} zadaje {dmg} obrażeń")


def atak_potwora(player, monster):
        player['hp'], dmg = zadaj_obrazenia(player['hp'], monster['atak'],monster['nazwa'] )
        print(f"{monster['nazwa']} zadaje {dmg} obrażeń")

def uzyj_mikstury(player, mikstura_leczenia):
    if player['ekwipunek']['mikstura'] > 0:
        player['ekwipunek']['mikstura'] -= 1
        player['hp'] = min(player['hp'] + mikstura_leczenia, player['max_hp'])
        print("Używasz Mikstury")
        print(f"Pozostałe mikstury: {player['ekwipunek']['mikstura']}")
    else:
        print("Brak mikstur")

def to_celsius(f):
    celsius = (5/9 * (f-32))
    return celsius

def heat_damage(fahrenheit):
    celsius = to_celsius(fahrenheit)
    if celsius < 25:
        return 0
    elif 25 <= celsius <= 35:
        return 5
    else:
        return 10

def apply_heat_damage(player,fahrenheit):
    damage = heat_damage(fahrenheit)
    player['hp'] -= damage
    return player['hp']



while monster['hp'] > 0 and player['hp'] > 0:
    player_Choice = input("podaj Wybór: ")
    if player_Choice == '1':
        atak_gracza(player, monster)
        pokaz_hp(player, monster)

    elif player_Choice == '2':
        uzyj_mikstury(player, mikstura_leczenia)
        pokaz_hp_gracza(player)

    if monster['hp'] > 0:
        atak_potwora(player, monster)
        pokaz_hp(player, monster)

if player['hp'] == 0:
    print("Wygrał smok")
else:
    print("Wygrał Rycerz")













