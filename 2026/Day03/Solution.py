from itertools import combinations
grid=[]
with open("2026/Day03/input.txt") as file:
    for line in file:
        grid.append([i for i in line.strip()])
answer1=0
answer2=0
m=len(grid)
n=len(grid[0])
trees=[]
setTree=set()
for i in range(0,m):
    for j in range(0,n):
        if grid[i][j]=="#":
            trees.append((i,j))
            setTree.add((i,j))
for (firstPoint),(secondPoint) in list(combinations(trees,2)):
    x1,y1=firstPoint
    x2,y2=secondPoint
    dx = x2 - x1
    dy = y2 - y1
    if y1 == y2 and x2 > x1:
        dist = x2 - x1
        if (x1, y1 + dist) in setTree and (x2, y2 + dist) in setTree:
            answer1 += 1
            answer2+=1
    if x2 > x1 and y2 > y1:
        if (x1 - dy, y1 + dx) in setTree and (x2 - dy, y2 + dx) in setTree:
            answer2 += 1

print("First Answer:",answer1)
print("Second Answer:",answer2)