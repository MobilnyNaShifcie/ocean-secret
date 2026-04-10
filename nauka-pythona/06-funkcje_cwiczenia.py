# def przywitaj(imie):
#     return f"cześć {imie}"
#
# print(przywitaj('Kuba'))

# def kwadrat(a):
#     return a*a
#
# print(kwadrat(4))
# def sprawdz():
#     tekst = input("podaj cos: ")
#     if tekst == 'tak':
#         return "OK"
#     else:
#         return 'NIE'
#
# print(sprawdz())
# def sprawdz():
#     while True:
#         tekst = input("Podaj cos: ")
#         if tekst == 'tak':
#             return 'OK'
#         else:
#             print("sprobuj jeszcze raz")
#
# print(sprawdz())
# def attack_area(r):
#     pi = 3.14
#     weapon_area = pi * r * r
#     return weapon_area
#
# weapons_length = {'sword_length': 1.0, 'spear_length':  2.0, 'axe_length':  1.5, "dagger_length": 0.8}
#
# for name, length in weapons_length.items():
#     weapons_name = name.replace("_length","").capitalize()
#     print(f"{weapons_name}: length {length}m -> area {round(attack_area(length),2)}")


def to_celsius(f):
    celsius = (5/9 * (f-32))
    return celsius

def test(f):
    c = round(to_celsius(f), 2)
    print(f"{f} degrees fahrenheit is {c} degrees celsius")

test(100)


