import math
x = int(float(input()))

s = 2

for i in range(1,x):
    s = s*0.98
    

print(ceil(x/s))