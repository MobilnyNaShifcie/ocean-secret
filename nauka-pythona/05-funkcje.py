# print("start programu")
#
# def pobierz_wybor_gracza(gracz):
#     while True:
#         wybor = input(f"{gracz} podaj swoj wybor: ")
#         if wybor in opcje:
#             return wybor
#         print("Niepoprawny wybor!")
#
#
# gracz1_wynik = 0
# gracz2_wynik = 0
#
# opcje = ["kamien", "papier", "nozyczki"]
#
# while gracz1_wynik != 3 and gracz2_wynik != 3:
#     print("nowa runda")
#     wybor_gracza1 = pobierz_wybor_gracza("Gracz1")
#     wybor_gracza2 = pobierz_wybor_gracza("Gracz2")
#
#     if ((wybor_gracza1 == "papier" and wybor_gracza2 == "kamien") or
#         (wybor_gracza1 == "kamien" and wybor_gracza2 == "nozyczki") or
#         (wybor_gracza1 == "nozyczki" and wybor_gracza2 == "papier")):
#         print("Gracz1 wygral")
#         gracz1_wynik += 1
#     elif wybor_gracza1 == wybor_gracza2:
#         print("Remis")
#     else:
#         print("Gracz2 wygral")
#         gracz2_wynik += 1
#
#     print(f"Wynik: Gracz1 {gracz1_wynik} : {gracz2_wynik} Gracz2")
#
# if gracz1_wynik > gracz2_wynik:
#     print("Cala gre wygral Gracz1")
# else:
#     print("Cala gre wygral Gracz2")

# def przywitaj(imie):
#     print(f"siema! {imie}")
# przywitaj("Kuba")
# def dodaj(a,b):
#     return a + b
# wynik = dodaj(3,6)
# print(wynik)
# def dodaj(a,b):
#     return a + b
# wynik = (2,3)
# print(wynik)
def test(x):
    x = x + 10
    return x
a = 5
test(a)
print(test(a))
a = test(5)
print(a)
