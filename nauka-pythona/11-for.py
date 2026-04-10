# cities = ["Poznań","Gdynia","Kraków","Warszawa","Szczecin"]
#
# cities = [city for city in cities if city != "Warszawa"]
# print(f"Usunięto z Polski Warszawę,{cities} Dobra robota!")
# numbers = [3, 7, 10, 15, 20]
#
# big_number = [number for number in numbers if number > 10]
# print(big_number)
# names = ["adam","ewa","ola"]
#
# upper_names = [name.upper() for name in names]
# print(upper_names)
# players = {
#     "knight": {"hp": 100},
#     "mage": {"hp": 40},
#     "tank": {"hp": 150}
# }
# easy_to_play_class = [name for name in players if players[name]["hp"] > 80]
# print(easy_to_play_class)


# cauntries = ['Polska','Niemcy','Francja']
# capitals = ['Warszawa','Berlin','Paris']
#
# for cauntry, capital in zip(cauntries,capitals):
#     print(f"stolicą państwa {cauntry} jest {capital}")
# cities = ['Warszawa','Gdynia','Gdańsk','Katowice','Gniezno','Kraków']
#
# for city in cities:
#     if city[0] == 'K':
#         print(city)
#
# for number, city in enumerate(cities, start =1):
#     print(number,city)

book = {'title': 'W pustyni i w puszczy',
        'author': 'Henryk Sienkiewicz',
        'release_year': 1911,
        'country': 'Poland',
        'type': 'Powieść Przygodowa'}

# for key in book:
#     print(f"{key}:{book[key]}")
for key, value in book.items():
    print(key,value)