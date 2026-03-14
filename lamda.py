# def double(x):
#  return x*2
def appl(fx,value):
    return fx(value)+6
double=lambda x: x*2
cube=lambda x: x*x*x
avg=lambda x,y,z: (x+y+z)/3

print(double(5))
print(cube(4))
print(avg(10,20,30))
print(appl(lambda x: x*x*x,2))