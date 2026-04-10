
# def your_gender(name):
#
#     if name == 'Kuba':
#         return 'Male'
#     elif name[-1] == 'a':
#         return 'Female'
#     else:
#         return 'Male'
#
# user_name = input("podaj imię: ")
# result = your_gender(user_name)
# print(f"{user_name} is {result}")
#

# def test(x):
#     x = x + 1
#     return x
#
# x = 5
# print(test(x))
# print(x)
# def change_hp(player):
#     player["hp"] -= 10
#
# player = {"hp": 100}
#
# change_hp(player)
# print(player)

def test(lst):
    new_list = [x * 2 for x in lst]
    return new_list

numbers = [1, 2, 3]
numbers = test(numbers)
print(numbers)











