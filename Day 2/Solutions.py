import pandas as pd
import numpy as np

print("Hello world!")

input = "brgvvbbrbvgbgbrggoogrrrgvborrbrrrogrvbgobrrrgrbgrbvgrvrrgbbbrgrvgbrgbbgoogbrgggrvrrrrrrvrbbogbbbvroovgrggvobrgbrorbogorbbbovoorogrrbgvrgrrroobrvrorrgggvbovbrbgrgbroovrogogrbgbvgoggvobgrvbvgoogroorgbrrvvrbgrgvovbgggvooorgrrvbbrbgbgbbrogogbovrrbborvrgogrogovrrbvrgrbggrrggggrbgbrvogbggrvgvrrbobrovgvbrvgbrobrrrrrbgrrbvrogrboogrorrbvbgrggrrbrrbborrrbgvgrbrgogvorrgbbgbgobvgrgbbggrrbrrbggrvgggvrovrroggrorrrvgrvovvvrrbbbrbrvbbvrrorgborbbgrggrbvvgvbbbgrbgoovvbgbvgogovrvrgggbggrorgggrrbboboobogrbbrrvgrbgbbvrbrogogbgrbbgvgorogbvgrgobvrvgooovrgovgrvgrgvbbbvggggrrrggoobvvvvrorvbgogrrbgbbrgvgrvbvggogbogvrrgrvobborvbrorborbrvgrrrroggggvggvgggbgbvbbrooggvgbbovrovrbrrroogobvobrvrggvgogororbggoobggbbooboovrvogorvvbggrbgrbrbgoggbbvrogoorogrgbbggorgbggggogbovrrgrbrobrgroobbggbgbrrgrrrbgbrgbbrvggrbvgroogrrrrrbbrgvgvgorovvvobbgoobovvrvgobroggbgbgbbbvrggbgorogogvrgggoboogvvvrrbbogorgrgrrorrrgrrrrvrgbrbbgrrgvggvogogbvororrrobggrrogovbbrobogbbovrrgrgvgrrrorvgbrbbgbgrvorrrbvoovrggbvbgrgvrorvobvgrrgvgrrovbrbgvbbobgrggogbborrrrbrrbbgogovrrrogoggrovrrgrrvgvggvgrobbobvoovrggo"

def position(letter):#this should've just been a disctionary lmao
    if letter == "r": 
        return 0
    elif letter == "o":
        return 1
    elif letter == "y":
        return 2
    elif letter == "g":
        return 3
    elif letter == "b":
        return 4
    elif letter == "v":
        return 5

distanceTravelled = 0
startingPosition = 0
print(startingPosition)
for i in range(0,len(input)):
    nextPosition = position(input[i])
    if nextPosition>startingPosition:
        distanceTravelled+=(nextPosition-startingPosition)
    else:
        distanceTravelled+=6+(nextPosition-startingPosition)
    startingPosition = nextPosition
print("Part 1:")
print(distanceTravelled)

numberReds = input.count('r');
print(numberReds)
numberOranges = input.count('o');
print(numberOranges)
numberYellows = input.count('y');
print(numberYellows)
numberGreens = input.count('g');
print(numberGreens)
numberBlues = input.count('b');
print(numberBlues)
numberViolets = input.count('v');
print(numberViolets)

print("Part 2:")
totalLength = 6*len(input)-1-1-1-2
print(totalLength)