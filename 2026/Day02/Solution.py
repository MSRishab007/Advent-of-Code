from collections import Counter
mapping={
    "r":0,
    "o":1,
    "y":2,
    "g":3,
    "b":4,
    "v":5
}
answer1=0
current=0
mapk=Counter()
with open(r"2026\Day02\input.txt", "r") as file:
    program=file.read().strip()
    for i in program:
        mapk[i]+=1
        x=mapping[i]
        if x<=current:
            answer1+=(6-current+x)
        else:
            answer1+=(x-current)
        current=x
print("First Answer:",answer1)

optimal="rvbgyo"
answer2=0
previous=0
for i in optimal:
    if i in mapk:
        answer2+=6*(mapk[i]-1)
        answer2+=(6-previous+mapping[i]) if mapping[i]<=previous else (mapping[i]-previous)
        previous=mapping[i]
print("Second Answer:",answer2)
