mapping={
    "r":0,
    "o":1,
    "y":2,
    "g":3,
    "b":4,
    "v":5
}
reverse_mapping={v:k for k,v in mapping.items()}
answer1=0
with open(r"2026/Day04/input.txt") as file:
    data = file.read().splitlines()
    for i in data:
        n=len(i)
        for j in range(1,n+1):
            flag=True
            temp=[-1 for k in range(0,j)]
            for k in range(0,n):
                actual=i[k]
                expected=temp[k%j]
                if  actual not in mapping:
                    continue
                actual=mapping[i[k]]
                if expected==-1:
                    temp[k%j]=actual
                elif expected!=actual:
                    flag=False
                    break
            if flag:
                answer1+=j
                break                  
print("First Answer:",answer1)
answer2=0
with open(r"2026/Day04/input.txt") as file:
    data = file.read().replace("\n","")
    n=len(data)
    for j in range(1,n+1):
        flag=True
        temp=[-1 for k in range(0,j)]
        for k in range(0,n):
            actual=data[k]
            expected=temp[k%j]
            if  actual not in mapping:
                continue
            actual=mapping[data[k]]
            if expected==-1:
                temp[k%j]=actual
            elif expected!=actual:
                flag=False
                break
        if flag:
            answer2+=j
            break
print("Second Answer:",answer2)