Arr=list(map(int,input().split()))
Elem=int(input())
Count=0
for i in Arr:
  if i==Elem:
    Count+=1
print(Count)