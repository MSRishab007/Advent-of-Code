from itertools import combinations
grid=[]
with open("2026/Day03/input.txt") as file:
    for line in file:
        grid.append([i for i in line.strip()])
answer1=0
m=len(grid)
n=len(grid[0])
trees=[]
setTree=set()
for i in range(0,m):
    for j in range(0,n):
        if grid[i][j]=="#":
            trees.append((i,j))
            setTree.add((i,j))
print("Trees:",trees)
for (firstPoint),(secondPoint) in list(combinations(trees,2)):
    x1,y1=firstPoint
    x2,y2=secondPoint
    if x1!=x2 and y1!=y2 and (x1,y2) in setTree and (x2,y1) in setTree and x2-x1==y2-y1:
        answer1+=1
print("First Answer:",answer1)