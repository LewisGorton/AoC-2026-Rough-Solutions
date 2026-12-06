import pandas as pd
import numpy as np
import sympy as sp
from sympy import symbols, Abs, Eq, solve, fraction

df = pd.read_excel("inputs.xlsx")
df = df.to_numpy()
connections = {}
numberConnections = {}
[numberRows, numberColumns] = df.shape


for row in range(numberRows):
    currentRow = df[row]
    if not currentRow[0] in connections.keys():
        connections[currentRow[0]] = set()
    for column in range(1,numberColumns):
        if not np.isnan(currentRow[column]):
            connections[currentRow[0]].add(currentRow[column])
            if not currentRow[column] in connections.keys():
                connections[currentRow[column]] = set()
            connections[currentRow[column]].add(currentRow[0])
for row in range(numberRows):
    currentRow = df[row]
    connections[currentRow[0]].discard(currentRow[0])
for connection in connections.keys():
    currentRow = df[row]
    numberConnections[connection] = len(connections[connection])
sortedNumberConnections = {k: v for k,v in sorted(numberConnections.items(),key = lambda item:item[1])}


corners = list(sortedNumberConnections.keys())[:4]

def getNextConnections(currentConnections):
    nextConnections = {x for x in currentConnections}
    for checkConnection in currentConnections:
        for connection in connections[checkConnection]:
            nextConnections.add(connection)
    return nextConnections

#uncomment if you want to see part 1 work
minDistances = {}
totalNumbers = len(connections.values())
for number in connections.keys():
    minDistances[number] = {}
    minDistances[number][number] = 0
    currentConnections = set()
    currentConnections.add(number)
    for connection in connections[number]:
        minDistances[number][connection] = 1
        currentConnections.add(connection)
    connectionDepth = 2
    while len(currentConnections)<totalNumbers:
        nextConnections = getNextConnections(currentConnections)
        notFoundConnections = nextConnections - currentConnections
        currentConnections = {x for x in nextConnections}
        for notFound in notFoundConnections:
            minDistances[number][notFound] = connectionDepth
        connectionDepth +=1
        if connectionDepth>totalNumbers+10:
            print("it's fucked")
            print(currentConnections)
            break
for checkPoint in minDistances.keys():
    if minDistances[checkPoint][corners[0]] == minDistances[checkPoint][corners[1]] and minDistances[checkPoint][corners[0]] == minDistances[checkPoint][corners[2]] and minDistances[checkPoint][corners[3]]:
        print(checkPoint)

#part 2
origin = np.float64(2026.0)
print("Below are the mindistances (sum of the 2D vector coordinates, not pythagoras) of the number 2026 from the corners")
print(minDistances[origin][corners[0]])
print(minDistances[origin][corners[1]])
print(minDistances[origin][corners[2]])
print(minDistances[origin][corners[3]])
print("You can check these add to 160")

point1 = np.float64(1.0)
print("Below are the mindistances of the number 1 from the corners")
print(minDistances[point1][corners[0]])
print(minDistances[point1][corners[1]])
print(minDistances[point1][corners[2]])
print(minDistances[point1][corners[3]])
print("You can check these add to 160")

point2 = np.float64(2.0)
print("Below are the mindistances of the number 2 from the corners")
print(minDistances[point2][corners[0]])
print(minDistances[point2][corners[1]])
print(minDistances[point2][corners[2]])
print(minDistances[point2][corners[3]])
print("You can check these add to 160")

point3 = np.float64(3.0)
print("Below are the mindistances of the number 3 from the corners")
print(minDistances[point3][corners[0]])
print(minDistances[point3][corners[1]])
print(minDistances[point3][corners[2]])
print(minDistances[point3][corners[3]])
print("You can check these add to 160")

#Now, two of these distances will always add up to 80, because two corners are always opposite each other
corner1 = corners[0] #picking this as the origin, trivially
if minDistances[point1][corners[0]]+minDistances[point1][corners[1]] == np.float64(80.0):
    corner2 = corners[2]
else:
    corner2 = corners[1]

#Following this, we can calculate first coordinates (x,y) by noting x+y=31, and 40-x+y=17 (for my inputs)
#This is because we're first setting the orientation so that the origin is corners[0] and the (40,0) is whichever next corner
#doesn't add up to 80 i.e. isn't opposite

y1 = (minDistances[point1][corner1]+minDistances[point1][corner2]-40)/2
x1 = minDistances[point1][corner1]-y1
print("Point 1 coordinates are:", x1, y1)

y2 = (minDistances[point2][corner1]+minDistances[point2][corner2]-40)/2
x2 = minDistances[point2][corner1]-y2
print("Point 2 coordinates are:", x2, y2)

y3= (minDistances[point3][corner1]+minDistances[point3][corner2]-40)/2
x3 = minDistances[point3][corner1]-y3
print("Point 3 coordinates are:", x3, y3)

#now, to map these to our actual coordinates, we must apply the roation matrix [[0,-1],[1,0]]^{0,1,2,3} to the coordinates and add
#some constant vector
#In order for these to be consistent, we require Ax+a=y for all x and y
#We can calculate a using the first two points, by doing a = y-Ax, and then plugging in x_3 to see if it gives us y_3

# translationMatrix = np.array([[0,-1],[1,0]])
# for numberTransitions in range(4):
#     if np.float64(np.linalg.matrix_power(translationMatrix,0)):
#         actualNumber = numberTransitions
#         break
#I'm really sorry if you're reading this, but I've just realised from my outputs no rotation is needed for my inputs lol
#Therefore I'm not going to bother finding it, and instead I just need the translation 20,-26 to minDistance

y= (minDistances[origin][corner1]+minDistances[origin][corner2]-40)/2
x = minDistances[origin][corner1]-y
print("Point origin coordinates are:", x, y)
y=y+26
x=x+20
print("After translation, they are:",x,y)

# let (x(i),y(i)) denote the coordinates of corner(i):

#abs(x0-47)+abs(y0-30)=31 (=minDistances[point1][corners[0]])
#abs(x1-47)+abs(y1-30)=49
#abs(x2-47)+abs(x2-30)=17

#abs(x0-29)+abs(y0-59)=42
#abs(x1-29)+abs(y1-59)=38
#abs(x2-29)+abs(x2-59)=64

#abs(x0-56)+abs(y0-35)=45
#abs(x1-56)+abs(y1-35)=35
#abs(x2-56)+abs(y2-35)=13

#following this, to find (x,y) (coordinates of the point 2026), we need

#abs(x0-x)+abs(y0-y) = 53 (=minDistances[origin][corner[0]])
#abs(x1-x)+abs(y1-y) = 27
#abs(x2-x)+abs(y2-y) = 49

#we first find x(i) and y(i) by solving the simultaenous equations using sympy; code modified and found here https://stackoverflow.com/questions/72180262/how-to-solve-this-equation-involving-an-absolute-term-in-sympy

# x = symbols('x', real=True)
# expr = Eq(Abs(2 + 36/(x - 2)) - 6,0)
# expr = expr.simplify()

# solutions = solve(expr,(x))
# print(solutions)
# # out: [-5/2, 11]

# x0,x1,x2,y0,y1,y2 = symbols('x0 x1 x2 y0 y1 y2', real=True)

# expr1 = Eq(Abs(x0-47)+Abs(y0-30),31).simplify()
# expr2 = Eq(Abs(x1-47)+Abs(y1-30),49).simplify()
# expr3 = Eq(Abs(x2-47)+Abs(y2-30),17).simplify()
# expr4 = Eq(Abs(x0-29)+Abs(y0-59),42).simplify()
# expr5 = Eq(Abs(x1-29)+Abs(y1-59),38).simplify()
# expr6 = Eq(Abs(x2-29)+Abs(y2-59),64).simplify()
#expr7 = Eq(Abs(x0-56)+Abs(y0-35),45)
#expr8 = Eq(Abs(x1-56)+Abs(y1-35),35)
#expr9 = Eq(Abs(x2-56)+Abs(y2-35),13)

#solutions = solve([expr1,expr2,expr3,expr4,expr5,expr6],(x0,x1,x2,y0,y1,y2))
#print(solutions)
# out: [-5/2, 11]

""" x0,x1,x2,y0,y1,y2,x,y = sp.symbols('x0 x1 x2 y0 y1 y2 x y',real=True)
expr1 = Eq(Abs(x0-47)+Abs(y0-30),31)
expr2 = Eq(Abs(x1-47)+Abs(y1-30),49)
expr3 = Eq(Abs(x2-47)+Abs(y2-30),17)
expr4 = Eq(Abs(x0-29)+Abs(y0-59),42)
expr5 = Eq(Abs(x1-29)+Abs(y1-59),38)
expr6 = Eq(Abs(x2-29)+Abs(y2-59),64)
expr7 = Eq(Abs(x0-56)+Abs(y0-35),45)
expr8 = Eq(Abs(x1-56)+Abs(y1-35),35)
expr9 = Eq(Abs(x2-56)+Abs(y2-35),13)
#expr10 = Eq(Abs(x0-x)+Abs(y0-y),53)
#expr11 = Eq(Abs(x1-x)+Abs(y1-y),27)
#expr12 = Eq(Abs(x2-x)+Abs(y2-y),49)

solutions = solve([expr1,expr2,expr3,expr4,expr5,expr6,expr7,expr8,expr9],(x0,x1,x2,y0,y1,y2),dist=True)#,expr10,expr11,expr12],(x,y),dict=True)
print(solutions) """
# out: [-5/2, 11]


# coordinates = {}
# #here, I'm going to set up 2026 to be the origin point
# coordinates[np.float64(2026)] = (0,0)
# #and then I'm going to define up, down, left, right by random
# nextCoordinates = [(1,0),(-1,0),(1,0),(-1,0)]
# currentCoordinateIndex = 0
# for connection in connections[np.float64(2026)]:
#     coordinates[connection] = nextCoordinates[currentCoordinateIndex]
#     currentCoordinateIndex += 1
# #print(coordinates)
#nice, so now we have a bases for all directions; we now note that the coordinates of the
#ajoining two points will be the intersection of their two connections
#e.g. for (-1,1), this will be the intersection of the connections made to the number
# at (-1,0) and (0,1)