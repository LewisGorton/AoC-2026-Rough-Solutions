from itertools import product
import math
import regex
import re
with open("input.txt","r") as file:
    input = file.readlines()
print("Hello world!")

totalLength = 0
for code in input:
    code = code.replace("\n","")
    code = re.sub(r'\?',r'.',code)
    #print(code)
    distinctLetters = set(code.replace(r".",""))
    #print(distinctLetters)
    #print(distinctLetters)
    if len(distinctLetters)==0:
        totalLength += 1
    else:
        distinctLetters = list(distinctLetters)
        notFound = True
        permutationSize = 0
        while permutationSize < len(code) and notFound:
            permutationSize +=1
            repeatLength = math.ceil(len(code)/permutationSize)
            comb = list(product(distinctLetters,repeat = permutationSize))
            #print(permutationSize)
            #print(comb)
            for i in comb:
                #print("".join(i))
                #print(i)
                #print(repeatLength)
                repeatTest = "".join(i)*repeatLength
                #print(repeatTest)
                #print(code)
                #if("".join(i)=="ovyvo"):
                    #print("is testing")
                if bool(regex.search(code,repeatTest)):
                    notFound = False
                    #print("Worked")
                    #print(code)
                    #print(i)
                    break
        totalLength += permutationSize

print(totalLength)

totalLength = 0
inputString = ""
for code in input:
    code = code.replace("\n","")
    code = re.sub(r'\?',r'.',code)
    inputString += code
print(inputString)
inputString = list(inputString)
#withoutDots = re.sub(r'.',"",code)

currentString = list(r".")
#notFound = True

i = 0
while i<len(inputString):
    letterCheck = inputString[i]
    if currentString[i%len(currentString)] != letterCheck:
        if currentString[i%len(currentString)] == r".":
            currentString[i%len(currentString)] = letterCheck
            i = i+1
        elif letterCheck == ".":
            i=i+1
        else:
            currentString = list((len(currentString)+1)*r".")
            i = 0
    else:
        i = i+1

print(len(currentString))

#tyche idea on how to solve
#I wanna avoid loops because they're disgusting
#maybe sims dimension should be the length of the length of barcode
#and then i can be the letter, and it has a bunch of trues
#maybe actually we set up a variable that's literally just the last combination that was set up for each index i
#like, 1 obviously won't work, but this'll be set up to be i,j such that 1,j = [1,(j-1)]
#yeah that'll work somert like that