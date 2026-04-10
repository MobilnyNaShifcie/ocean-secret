# monster_list = ['cyklop', 'pająk','dziki pies', 'smok']
# print(monster_list)
# monster_list.append('wampir')
# print(monster_list)
# monster_list.remove('dziki pies')
# print(monster_list)
#
# for monster in monster_list:
#     print(monster)
# monster_list = ['cyklop', 'pająk', 'smok' ]
# if monster_list[2] == 'smok':
#     print("Smok znaleziony")
# else:
#     print("Nie ma smoka")

# monster_list = ['cyklop', 'pająk', 'smok' ]
# print(monster_list)
# if 'smok' in monster_list:
#     print("Smok znaleziony")
# else:
#     print("Nie ma smoka")
# monster_list = ['cyklop', 'pająk', 'smok' ]
# if 'smok' in monster_list:
#     monster_list.remove('smok')
# else:
#     monster_list.append('smok')
# monster_list = ['cyklop', 'pająk', 'smok' ]
# for monster in monster_list:
#     if monster == "pająk":
#         print("Mały wróg")
#     elif monster == "smok":
#         print("Boss")
#     else:
#         print("Zwykły potwór")
# items = ["miecz", "tarcza", "mikstura"]
# items.append("hełm")
# items.remove("tarcza")
# print("Masz",(len(items)),"przedmiotów")
# items = ["miecz", "mikstura", "hełm"]
# for item in items:
#     print(f"posiadasz: {item}")
# animals = ['kot','słoń','mysz','pies','cytryna']
# print(animals)
# animals.append('koń')
# print(animals)
# animals.remove('cytryna')
# print(animals)
# animals[0] = 'tygrys'
# print(animals)
# tranzakcje = []
# WYBOR = None
#
# while WYBOR != '0':
#     print('0 koniec operacji\n1 wplac kase\n2 wyplac kase\n3 sprawdź saldo\n4 uznania\n5'
#           ' 3 ostatnie tranzakcje')
#     WYBOR = input('wybierz opcje: ')
#
#     if WYBOR == '1':
#         kwota = input("podaj kwotę do wpłaty: ")
#         tranzakcje.append(int(kwota))
#
#     elif WYBOR == '2':
#         kwota = input("podaj kwote do wypłaty: ")
#         tranzakcje.append(-int(kwota))
#     elif WYBOR == '3':
#         print(f"saldo = {sum(tranzakcje)}")
#     elif WYBOR == '4':
#         uznania = [kwota for kwota in tranzakcje if kwota > 0]
#         print(f"uznania: {sum(uznania)}")
#     elif WYBOR == '5':
#         print(f" ostatnie tranzakcje: {tranzakcje[-3:]}")
#
#
#     print(tranzakcje)


