import numpy as np
import math

print("Hello world!")

seed = "spwrnjck"
passwordStart = 1680+100000000000000
passwordLength = 16

#I did part 1 in excel lol

def returnIndex(n):
    if n<=8:
        return n-1
    n = n-8
    upperTriangle = math.ceil(0.5*(-1+math.sqrt(1+8*n)))#This gives the next triangular number "after" n
    i = int(0.5*float(upperTriangle*(upperTriangle+1)) - n)
    n = upperTriangle + i
    return returnIndex(n)

password = ""
for i in range(passwordStart,passwordStart+passwordLength):
    password = password + seed[returnIndex(i)]
print(password)
