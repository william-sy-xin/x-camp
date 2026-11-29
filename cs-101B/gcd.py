x,y = map(int,input().split(" "))

if x ==0:
    print(y)
elif y == 0:
    print(x) 
else:
    while y != 0:
        x, y = y, x % y
    print(x)