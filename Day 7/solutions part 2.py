#import pandas as pd
import numpy as np
#import matplotlib.pyplot as plt
#import csv
#import random

#print("Hello world!")

with open("inputs.txt",'r') as file:
    inputs = file.readlines()
numberLines = len(inputs)
x =[]
y=[]
Locations = []
NumberLocations = 0
Equations = []
for inputIndex in range(numberLines):
    input = inputs[inputIndex]
    input = input.strip('\n')
    currentLocation = input[:input.find("is")-1]
    if not currentLocation in Locations:
        Locations.append(currentLocation)
        NumberLocations += 1
    Equations.append([0]*NumberLocations)
    LocationIndex = Locations.index(currentLocation)
    Equations[inputIndex][LocationIndex] = 1 #whatever the equation is, it'll be 1 in the matrix at the start reference
    if "at" in input:
        xString = input[input.find("at")+3:input.find(",")]
        x.append(float(xString))
        yString = input[input.find(",")+1:]
        y.append(float(yString))
        #and that's it! that gives us the equation Location = (x,y)
    elif "from" in input:
        #Saying A is (1,2) from B is the same as saying A-B = (1,2)
        xString = input[input.find("is")+3:input.find(",")]
        x.append(float(xString))
        yString = input[input.find(",")+1:input.find("from")-1]
        y.append(float(yString))
        fromLocation = input[input.find("from")+5:]
        if not fromLocation in Locations:
            Locations.append(fromLocation)
            Equations[inputIndex].append(-1)
            NumberLocations += 1
        else:
            Equations[inputIndex][Locations.index(fromLocation)] = -1
    else:#between is the same as saying a=0.5(b+c) i.e. a-0.5b-0.5c = 0
        x.append(0)
        y.append(0)
        firstLocation = input[input.find("between")+8:input.find("and")-1]
        if not firstLocation in Locations:
            Locations.append(firstLocation)
            Equations[inputIndex].append(-0.5)
            NumberLocations +=1
        else:
            Equations[inputIndex][Locations.index(firstLocation)] = -0.5
        
        secondLocation = input[input.find("and")+4:]
        if not secondLocation in Locations:
            Locations.append(secondLocation)
            Equations[inputIndex].append(-0.5)
            NumberLocations += 1
        else:
            Equations[inputIndex][Locations.index(secondLocation)] = -0.5
A = np.zeros([len(Equations),NumberLocations])
for equationIndex in range(len(Equations)):
    numVars = len(Equations[equationIndex])
    for locationIndex in range(numVars):
        A[equationIndex,locationIndex] = Equations[equationIndex][locationIndex]
x_vector = np.array(x)
y_vector = np.array(y)
solutions_x = np.linalg.lstsq(A,x_vector)
solutions_y = np.linalg.lstsq(A,y_vector)
print(Locations.index("SHOVEL"))
print(solutions_x[0][Locations.index("SHOVEL")])
print(solutions_y[0][Locations.index("SHOVEL")])
print("Solutions for X are:")
print(solutions_x[0][Locations.index("X")])
print(solutions_y[0][Locations.index("X")])
#print(solutions_x[Locations.index("SHOVEL")])
#print(Locations)
#if "at" in input: