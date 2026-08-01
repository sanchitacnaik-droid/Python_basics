#advanced function

#variable length argument
def func(*a):
    print(a)
func(1,2,3)

def add(*num):
    return sum(num)
print(add(1,100,1))

def stu(**det):
    print(det)
    for key,value in det.items():
        print(f"{key}:{value}")
stu(name="gh",age=89)

#lambda argument
add=lambda a,b:a+b
print(add(1,2))

double=lambda a:2*a
print(double(2))

stu=[
    {"name":"sanchi","mark":22},
    {"name":"saanchi","mark":24892},
    {"name":"saaanchi","mark":262}
]
stu.sort(key=lambda x:x["mark"])
print(stu)

#recursion
def fact(n):
    if n==1:
        return 1
    return n*fact(n-1)
print(fact(3))

#nested function
def outer(name):
    def inner():
        print(f"{name}")
    inner()
outer("sanchi")

def calc(a,b):
    def add():
        print(a+b)
    def sub():
        print(a-b)
    add()
    sub()
calc(2,4)
