from time import sleep

for counting in [10,9,8,7,6,5,4,3,2,1,0]:
    print(counting)
    sleep(1)
    if counting <= 3:
        sleep(2)
print('BOOM!')

