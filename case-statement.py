z=int(input("enter value of z:"))
match z:
 case 1:
    print("case is 1")
 case 0:
  print("case is 0")
 case _ if(z!=90):
  print(z,"is not 90")
 case _ if(z==90):
  print(z,"is 90")