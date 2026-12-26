Arr=list(map(int,input().split()))
Elem=int(input())
Found=False
for i in arr:
  if i==elem :
    Found=True
    break
if Found:
  print("element found")
else:
  print("element not found")