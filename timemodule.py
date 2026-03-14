import time
#timestamp=time.strftime('%H,%M,%S')
#print(timestamp)
timestamp=int(time.strftime('%H'))
#rint(timestamp)
#timestamp=time.strftime('%M')
#print(timestamp)
#timestamp=time.strftime('%S')
if(timestamp<=12):
    print("good morning")
elif(timestamp>=12 and timestamp<=6):
    print("good evening")
else:
    print("good night")