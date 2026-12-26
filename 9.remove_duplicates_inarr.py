Arr=list(map(int,input().split()))
New_arr=[]
for i in Arr:
  if i not in New_arr:
    New_arr.append(i)
print(New_arr)