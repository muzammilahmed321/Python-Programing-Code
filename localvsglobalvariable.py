# x=4
# print(x)
# def hello():
#  x=5
#  print(f"local x is {x}")
#  print(f"hello harry")

# print(f"global x is {x}")
# hello()
# print(f"global x is {x}")
x=10 #global varicble
def my_func():
    global x
    x=4#new global variable
    y=5
    print(y)
my_func()
print(x)


