price = int(input())
Deliver = int(input())

Store1 = 100 + Deliver + 15
Store2 = (price*0.85)+Deliver
store3 = price

MinPrice = Store1
i = 1
if Store2 < MinPrice:
    MinPrice = Store2
    i = 2
if store3 < MinPrice:
    MinPrice = store3
    i = 3
print(f"Store {i} : {(MinPrice):.2f} baht.")