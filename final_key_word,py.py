def f1():
  try:
   l=[1,4,6,10]
   i=int(input("enter a require indx"))
   print(l[i])
   return 1
  except:
    print("there is some error")
    return 0
  finally:
    print("i am always executed")
x=f1()
print(x)