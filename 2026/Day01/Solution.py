from collections import Counter 
mapk=Counter()   
with open(r"2026\Day01\input.txt", "r") as file:
    for line in file:
        data = int(line)
        mapk[data] += 1
nums=mapk.most_common()
answer1=nums[0][0]*nums[1][0]* nums[2][0]
answer2=nums[-1][0]*nums[-2][0]* nums[-3][0]
print("First Answer: ",answer1)
print("Second Answer: ",answer2)