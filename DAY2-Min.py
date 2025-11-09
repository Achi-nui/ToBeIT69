n = int(input())
min = None
max = None

for i in range (n):
    m = int(input())
    if max is None:
        max = m
    elif m > max:
        max = m

    if min is None:
        min = m  
    elif m < min:
        min = m
      
print(min,max)