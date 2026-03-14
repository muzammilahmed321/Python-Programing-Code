a=[1, 6, 7]
print(a)
print(type(a))
mark=[12,15,17,"harry", True,13,2,4,7,9]
#print(mark)
#print(mark[0])
#print(mark[1])
#print(mark[2])
#print(mark[3])
print(mark[-3])
print(mark[4-2])
print(mark[2])
print(mark[len(mark)-3])
if 12 in mark:
    print("yes")
else:
    print("no")
if "ary" in "harry":
    print("yes")
print(mark[1:-1])
print(mark[1:3])
print(mark[2:4:6])
arr2=[i*i for i in range(4)]
print(arr2)