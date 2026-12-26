Arr=list(map(int,input().split()))
Largest=0
for i in Arr:
  if i>Largest:
    Largest=i
print(Largest)