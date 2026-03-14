#def average(a=10,b=3):
    #print("average is ", (a+b)/2)

def average(*number):
    sum=0
    for i in number:
     sum=sum+i
    print("average is",sum/len(number))
average(4,6,10,12)
#average(a=5,b=7)
#average(b=3,a=2)
#def name(fname,mname="good by",lname="hello"):
    #print("hello",mname,lname)
#name("hi","by")