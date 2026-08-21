import math as ma
x = int(input("enter: "))

# Wilson's theorem requires checking the remainder (%) against x - 1
if x > 1 and (ma.factorial(x - 1) % x) == (x - 1):
    print("prime")
else:
    print("not prime")