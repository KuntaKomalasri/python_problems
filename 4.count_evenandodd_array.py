Arr=list(map(int,input().split()))
Even=0
Odd=0
for i in Arr:
  if i%2==0:
    Even+=1
  else:
    Odd+=1
print(Even , Odd)