import pandas as pd
import numpy as np

print("Hello world!")

with open("input.txt","r") as file:
    input = file.readlines()

print(input[0])

numberSquares = 0
numberLines = len(input)

for lineIndex in range(numberLines):
    input[lineIndex] = input[lineIndex] + "..........................................................................................................................................."
numberColumns = len(input[0])

print(numberLines,numberColumns)



for lineIndex in range(0,numberLines):
    for columnIndex in range(0,numberColumns-1):
        if input[lineIndex][columnIndex] == '#':
            for lineIndex2 in range(lineIndex,numberLines):
                for columnIndex2 in range(columnIndex+1,numberColumns-1):
                    if(input[lineIndex2][columnIndex2] == '#'):
                        rowDistance = lineIndex2 - lineIndex
                        columnDistance = columnIndex2 - columnIndex
                        if (lineIndex + columnDistance)<numberLines and (lineIndex2 + columnDistance)<numberLines and columnIndex2-rowDistance>=0:
                            if (input[lineIndex+columnDistance][columnIndex-rowDistance] == '#') and (input[lineIndex2+columnDistance][columnIndex2-rowDistance]=='#'):
                                numberSquares+=1
print(numberSquares)
# lineIndex = numberLines-2
# for columnIndex in range(0,numberColumns):
#     if input[lineIndex][columnIndex] == '#':
#         for columnIndex2 in range(columnIndex+1,numberColumns):
#             if(input[lineIndex][columnIndex2] == '#'):
#                 distance = columnIndex2 - columnIndex
#                 if (lineIndex + distance)<numberLines:
#                     if (input[lineIndex+distance][columnIndex] == '#') and (input[lineIndex+distance][columnIndex2]=='#'):
#                         numberSquares+=1
# print(numberSquares)

# lineIndex = numberLines-1
# for columnIndex in range(0,numberColumns-1):
#     if input[lineIndex][columnIndex] == '#':
#         for columnIndex2 in range(columnIndex+1,numberColumns-1):
#             if(input[lineIndex][columnIndex2] == '#'):
#                 distance = columnIndex2 - columnIndex
#                 if (lineIndex + distance)<numberLines:
#                     if (input[lineIndex+distance][columnIndex] == '#') and (input[lineIndex+distance][columnIndex2]=='#'):
#                         numberSquares+=1

# columnIndex = columnIndex -1
# for lineIndex in range(0,numberLines-1):
#     if input[lineIndex][columnIndex] == '#':
#         for lineIndex2 in range(lineIndex,numberLines):
#             for columnIndex2 in range(columnIndex+1,numberColumns-1):
#                 if(input[lineIndex2][columnIndex2] == '#'):
#                     rowDistance = lineIndex2 - lineIndex
#                     columnDistance = columnIndex2 - columnIndex
#                     if (lineIndex + columnDistance)<numberLines and (lineIndex2 + columnDistance)<numberLines and columnIndex2-rowDistance>=0:
#                         if (input[lineIndex+columnDistance][columnIndex-rowDistance] == '#') and (input[lineIndex2+columnDistance][columnIndex2-rowDistance]=='#'):
#                             numberSquares+=1
# print(numberSquares)