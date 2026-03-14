def febnaci(n):
 if(n==0):
  return 0
 elif(n==1):
  return 1
 else:
  return febnaci(n-1)+febnaci(n-2)
a=int(input("number of  term febanaci required:"))
for i in range (a):
 print(febnaci(i))
 