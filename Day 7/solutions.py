#import pandas as pd
#import numpy as np
import matplotlib.pyplot as plt
import csv
import random

print("Hello world!")

with open("inputs.txt",'r') as file:
    inputs = file.readlines()
numberLines = len(inputs)
for inputIndex in range(numberLines):
    inputs[inputIndex] = inputs[inputIndex].rstrip("\n")
for inputIndex in range(numberLines):
    if "from" in inputs[inputIndex]:
        trialInput = inputs[inputIndex]
        endLocation = trialInput[trialInput.find("from")+5:]
        startLocation = trialInput[:trialInput.find("is")-1]
        #print(endLocation)
        #print(startLocation)
        coordinatesString = trialInput[trialInput.find("is")+3:trialInput.find("from")-1]
        #print(coordinatesString)
        x = -int(coordinatesString[0:coordinatesString.find(",")])
        y = -int(coordinatesString[1+coordinatesString.find(","):])
        xString = str(x)
        if x>0:
            xString = "+"+xString
        yString = str(y)
        if y>0:
            yString = "+"+yString
        #print(x)
        #print(y)
        #print(xString)
        #print(yString)
        invertedCoordinates = xString+","+yString
        #print(invertedCoordinates)
        newInput = endLocation + " is " + invertedCoordinates + " from " + startLocation
        print(newInput)
        inputs.append(newInput)
        #print(trialInput)
        #print(newInput)
        trialInput = inputs[0]
    elif "between" in inputs[inputIndex]:
        trialInput = inputs[inputIndex]
        endLocation = trialInput[trialInput.find("and")+4:]
        startLocation = trialInput[trialInput.find("between")+8:trialInput.find("and")-1:]
        startingReference = trialInput[:trialInput.find("is")-1]
        #print(endLocation)
        #print(startLocation)
        #print(startingReference)
        newInput = startLocation +" is two-times " + endLocation + " and " + startingReference
        #print(newInput)
        newInput2 = endLocation +" is two-times " + startLocation + " and " + startingReference
        inputs.append(newInput)
        inputs.append(newInput)
numberLines = len(inputs)
print("umber of lines:" + str(numberLines))
startPositions = []
for inputIndex in range(numberLines):
    inputs[inputIndex] = inputs[inputIndex].rstrip("\n")
    startPositions.append(inputs[inputIndex][0:-1+inputs[inputIndex].find("is")])
print(inputs)
print(startPositions)

informationIndices = {}#Dictionary that will have every possible starting position, along with the indices in the startingPositions
#that contains information about it - checked in excel, the startingPositions aren't unique i.e. there are duplicates
for startIndex in range(numberLines):
    if startPositions[startIndex] in informationIndices:
        informationIndices[startPositions[startIndex]].append(startIndex)
    else:
        informationIndices[startPositions[startIndex]] = [startIndex]
print(informationIndices)

alreadyChecked = {}
# instruction = inputs[2]
# coordinatesString = instruction[instruction.find("is")+len("is "):instruction.find("from")-1]#Output is e.g. 16769,10803
# print(coordinatesString)
# print(len(coordinatesString))
# x = int(coordinatesString[0:coordinatesString.find(",")])
# print(x)
# y = int(coordinatesString[1+coordinatesString.find(","):])
# print(y)
# print(instruction[instruction.find("from")+5:])

instruction = inputs[12]
coordinatesString = instruction[instruction.find("and")+4:]#Output is e.g. 16769,10803
print(coordinatesString)
coordinateString2 = instruction[instruction.find("between")+8:instruction.find("and")-1]
print(instruction.find("between"))
print(instruction.find("and")-1)
print(coordinateString2)
infiniteLoopBreak = {}
infiniteLoopThreshold = 10
#@functools.lru_cache
CoordinatesFound = {}#This'll be our cache, because we don't want "Go to next one" to be a genuine possibility
def findCoordinates(name):
    #print(name)
    if name in CoordinatesFound:
        #print("finding coords in cache")
        return CoordinatesFound[name]
    if name in alreadyChecked:
        #alreadyChecked.pop(name)#Goes to the next item to check, without preventing this being checked in future
        #print("also skipping")
        return "Go to next one"
    
    if not name in informationIndices:
        CoordinatesFound[name]= "error"#Literally cannot find these coordinates - there's no info on them
        if name in alreadyChecked:
            alreadyChecked.pop(name)
        return "error"
    if name in infiniteLoopBreak:
        infiniteLoopBreak[name] += 1
        if infiniteLoopBreak[name]>infiniteLoopThreshold:
            infiniteLoopBreak[name]=0
            return "Go to next one"
    else:
        infiniteLoopBreak[name] = 1
    unshuffledInformationIndices = [x for x in informationIndices[name]]
    random.shuffle(unshuffledInformationIndices)
    for nextNameIndex in unshuffledInformationIndices:
        instruction = inputs[nextNameIndex]
        #print(instruction)
        if "at" in instruction:
            coordinatesString = instruction[instruction.find("is")+len("is at "):]#Output is e.g. 16769,10803
            x = int(coordinatesString[0:coordinatesString.find(",")])
            #print(x)
            y = int(coordinatesString[1+coordinatesString.find(","):])
            CoordinatesFound[name] = (x,y)
            if name in alreadyChecked:
                alreadyChecked.pop(name)
            return (x,y)
            #print(y)
        elif "from" in instruction:
            coordinatesString = instruction[instruction.find("is")+len("is "):instruction.find("from")-1]#Output is e.g. 16769,10803
            #print(coordinatesString)
            #print(len(coordinatesString))
            x = int(coordinatesString[0:coordinatesString.find(",")])
            #print(x)
            y = int(coordinatesString[1+coordinatesString.find(","):])
            #print(y)
            #alreadyChecked[instruction[instruction.find("from")+5:]] = 1
            if instruction[instruction.find("from")+5:] in alreadyChecked:
                continue
            
            toAddTo = findCoordinates(instruction[instruction.find("from")+5:])
            #alreadyChecked[instruction[instruction.find("from")+5:]] = 1
            if toAddTo == "Go to next one" or toAddTo == "error":
                continue
            CoordinatesFound[name] = (x,y)
            if name in alreadyChecked:
                alreadyChecked.pop(name)
            return tuple(map(sum,zip(toAddTo,(x,y))))
        elif "two-times" in instruction:
            
            toVector = findCoordinates(instruction[instruction.find("and")+4:])
            alreadyChecked[instruction[instruction.find("and")+4:]] = 1
            
            fromVector = findCoordinates(instruction[instruction.find("two-times")+10:instruction.find("and")-1])
            alreadyChecked[instruction[instruction.find("two-times")+10:instruction.find("and")-1]] = 1
            
            if toVector == "Go to next one" or toVector == "error" or fromVector == "Go to next one" or fromVector == "error":
                continue
            travelVector = tuple(-float(x) for x in fromVector)
            travelVector = tuple(map(sum,zip(travelVector,tuple(float(x) for x in toVector))))
            travelVector = tuple(2*x for x in travelVector)
            overallVector = tuple(map(sum,zip(toVector,tuple(float(x) for x in travelVector))))
            CoordinatesFound[name] = overallVector
            if name in alreadyChecked:
                alreadyChecked.pop(name)
            return overallVector
        else:#between case
            coordinatesString = instruction[instruction.find("and")+4:]#Output is e.g. 16769,10803
            if coordinatesString in alreadyChecked:
                continue
            checkFirst = findCoordinates(coordinatesString)
            alreadyChecked[coordinatesString] = 1
            #print(coordinatesString)
            coordinateString2 = instruction[instruction.find("between")+8:instruction.find("and")-1]
            if coordinateString2 in alreadyChecked:
                continue
            checkSecond = findCoordinates(coordinateString2)
            alreadyChecked[coordinateString2] = 1
            if checkFirst == "Go to next one" or checkFirst == "error" or checkSecond == "Go to next one" or checkSecond == "error":
                next
                continue
            foundCoords = tuple(float(x)/2 for x in checkFirst)
            foundCoords = tuple(map(sum,zip(foundCoords,tuple(float(x)/2 for x in checkSecond))))
            #print(checkFirst)
            #print(checkSecond)
            CoordinatesFound[name] = foundCoords
            if name in alreadyChecked:
                next
                alreadyChecked.pop(name)
            return foundCoords
    CoordinatesFound[name] = "error"
    if name in alreadyChecked:
        alreadyChecked.pop(name)
    return "error"#After trying every possibility, simply assume it's impossible
            #print(instruction.find("between"))
            #print(instruction.find("and")-1)
            #print(coordinateString2)

print("Coords for shovel are " + str(findCoordinates("SHOVEL")))#part 1 answer

#part 2

#filtering in excel will tell you that MSMWW is -14,-68 from X
# hence X is 14, 68 from MSMWW
firstTry = findCoordinates("X")
print("First try is " + str(firstTry))

coordinates = {}
for name in informationIndices.keys():
    coordinates[name] = findCoordinates(name)
print(coordinates)
#CoordinatesFoundOriginal = (x for x in CoordinatesFound)
numberTrials = 1000
for trialNumber in range(numberTrials):
    originalNames = [x for x in CoordinatesFound.keys()]
    d = {"a": 1, "b": 2, "c": 3, "d": 4}

# This shuffling is not in-place
    l = list(informationIndices.items())
    random.shuffle(l)
    informationIndices = dict(l)
    for name in originalNames:
        if CoordinatesFound[name] == "error":
            CoordinatesFound.pop(name)
    for name in informationIndices.keys():
        coordinates[name] = findCoordinates(name)
print(CoordinatesFound)
print(findCoordinates("X"))
#print(CoordinatesFound==CoordinatesFoundOriginal)
#okay, so now we know there aren't any cheap tricks, we move onto trying to invert the "from" statements
with open('dict.csv', 'w') as csv_file:  
    writer = csv.writer(csv_file)
    for key, value in CoordinatesFound.items():
       writer.writerow([key, value])
# allCoords = set()
# for name in informationIndices.keys():
#     allCoords.add(findCoordinates(name))
# allCoords.remove("error")

# print(allCoords)
# plt.scatter(*zip(*allCoords))
# plt.show()



""" trialInput = inputs[0]
endLocation = trialInput[trialInput.find("and")+4:]
startLocation = trialInput[trialInput.find("between")+8:trialInput.find("and")-1:]
startingReference = trialInput[:trialInput.find("is")-1]
#print(endLocation)
#print(startLocation)
#print(startingReference)
newInput = startLocation +" is two-times " + startingReference + " and "+ endLocation
#print(newInput)
#newInput = 
coordinatesString = trialInput[trialInput.find("is")+3:trialInput.find("from")-1]
print(coordinatesString)
x = -int(coordinatesString[0:coordinatesString.find(",")])
y = -int(coordinatesString[1+coordinatesString.find(","):])
xString = str(x)
if x>0:
    sString = "+"+xString
yString = str(y)
if y>0:
    yString = "+"+yString
print(x)
print(y)
print(xString)
print(yString)
invertedCoordinates = xString+","+yString
print(invertedCoordinates)
newInput = endLocation + " is " +invertedCoordinates + " from " + startLocation
print(trialInput)
print(newInput)

allCoords = set()
for name in informationIndices.keys():
    allCoords.add(findCoordinates(name))
allCoords.remove("error")

print(allCoords)
plt.scatter(*zip(*allCoords))
plt.show()

for inputIndex in range(numberLines):
    if "from" in inputs[inputIndex]:
        trialInput = inputs[inputIndex]
        endLocation = trialInput[trialInput.find("from")+5:]
        startLocation = trialInput[:trialInput.find("is")-1]
        #print(endLocation)
        #print(startLocation)
        coordinatesString = trialInput[trialInput.find("is")+3:trialInput.find("from")-1]
        #print(coordinatesString)
        x = -int(coordinatesString[0:coordinatesString.find(",")])
        y = -int(coordinatesString[1+coordinatesString.find(","):])
        xString = str(x)
        if x>0:
            sString = "+"+xString
        yString = str(y)
        if y>0:
            yString = "+"+yString
        #print(x)
        #print(y)
        #print(xString)
        #print(yString)
        invertedCoordinates = xString+","+yString
        #print(invertedCoordinates)
        newInput = endLocation + " is " +invertedCoordinates + " from " + startLocation
        #print(trialInput)
        #print(newInput) """