HP = int(input())
if HP <= 0:
    print("ERROR")
else:
    if HP >= 10000:
        print("Earth")
    if HP > 5000 and HP < 10000:
        print("Water")
    if HP > 1000 and HP <= 5000:
        print("Fire")
    if HP <= 1000:
        print("Air")