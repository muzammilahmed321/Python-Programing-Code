def func1():
 print(x)
def func2():
  print(x)
x=4
#if there is no local variable so global variable would be used
#it follow legb version of a
func1()
func2()