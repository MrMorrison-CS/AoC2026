# AoC 2026 day 1
from time import perf_counter
def getData():
    data = open("day1.txt","r").read().splitlines()
    return data

def countFreq(data):
    countList = dict.fromkeys(data)
    for each in data:
        countList.update({each: data.count(each)})
    return countList
        
def part1(numDict):
    pt1=1
    sortedDict = sorted(numDict, key=numDict.get, reverse=True)
    for i in range(3):
        res = sortedDict[i]
        pt1 = pt1*int(res)  
    return pt1

def part2(numDict):
    pt2=1
    sortedDict = sorted(numDict, key=numDict.get, reverse=False)
    for i in range(3):
        res = sortedDict[i]
        pt2 = pt2*int(res)
    return pt2

start = perf_counter()

numbers = getData()

numDict = countFreq(numbers)
pt1 = part1(numDict)
pt2 = part2(numDict)
end = perf_counter()
print("Part 1:",pt1)
print("Part 2:",pt2)
print("time elapsed:",end-start)
