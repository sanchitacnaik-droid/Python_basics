#Function (reusable block of code)

'''def name():
    print("hello")
name()

#parameter
def name(boy,girl):           #parameter
    print(f"{boy} married {girl}")
name("chiru","sanchi")         #positional argument
name(boy="chiraga",girl="sanchita")  #keyword argument

def tables(num):
    for i in range(1,11):
        print(F"{num}x{i}={num*i}")
tables(7)
tables(56)

#default parameter
def name(boy,girl="girll"):           
    print(f"{boy} married {girl}")
name("chiru")    

#returning value from the function
def func(num):
    return(int(num)*2)
a=2
c=func(3)
b=a+c
print(b) 

def func():
    x="sanchi"  #local variable
    print("hello")
    print(y)
y="chiru" #global variable '''


#HW
def greet():
    print("hello")
greet()

def greet_user(name):
    print(f"{name}")
greet_user("sanchi")

def func(num):
    return(int(num)*2)
a=8
b=func(3)
c=a+b
print(c)