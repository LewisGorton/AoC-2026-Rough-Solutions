import pandas as pd
import numpy as np

print("Hello world!")

with open("input.txt","r") as file:
    input = file.readlines()

print(input[0])

numberSquares = 0
numberLines = len(input)
numberColumns = len(input[0])

print(numberLines,numberColumns)

for lineIndex in range(0,numberLines):
    for columnIndex in range(0,numberColumns-1):
        if input[lineIndex][columnIndex] == '#':
            for columnIndex2 in range(columnIndex+1,numberColumns-1):
                if(input[lineIndex][columnIndex2] == '#'):
                    distance = columnIndex2 - columnIndex
                    if (lineIndex + distance)<numberLines:
                        if (input[lineIndex+distance][columnIndex] == '#') and (input[lineIndex+distance][columnIndex2]=='#'):
                            numberSquares+=1
                            print(distance)
                            print(lineIndex)
                            print(lineIndex+distance)
                            print(columnIndex)
                            print(columnIndex2)
print(numberSquares)