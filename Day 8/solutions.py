import numpy as np
import math

print("Hello world!")

seed = "spwrnjck"
passwordStart = 1680+100000000000000
passwordLength = 16
numberSteps = 0
#I did part 1 in excel lol


def returnIndex(n):#might be a nicer solution that scales as o(1). but o(srt(n)) is fast enough for 10^14. The number of steps outputted was 90
    if n<=8:
        return n-1
    n = n-8
    upperTriangle = math.ceil(0.5*(-1+math.sqrt(1+8*n)))#This gives the next triangular number "after" n
    i = int(0.5*float(upperTriangle*(upperTriangle+1)) - n)
    n = upperTriangle + i
    global numberSteps 
    numberSteps += 1
    return returnIndex(n)

password = ""
for i in range(passwordStart,passwordStart+passwordLength):
    password = password + seed[returnIndex(i)]
print(password)
print("number of steps for this was: "+str(numberSteps))
