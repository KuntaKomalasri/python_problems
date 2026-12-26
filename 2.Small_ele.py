Arr=list(map(int,input().split()))
Smallest=Arr[0]
for i in Arr:
  if i<Arr[0]:
    Smallest=i
print(Smallest)