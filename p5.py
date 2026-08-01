#tuple
# unmutable(cannot change),ordered,cannot modified it
name=("sanchi",8,True)
print(type(name))
# membership,index,len,count

#repeation
name=("jhb"*2)
print(name)

#add
tu1="jb"
tu2="ui"
print(tu1+" "+tu2)

#HW (tuple operation)
num1=(9,6,8,9,5)
print(num1[2:4])
num2=(9,7,5,9,0)
print(num1+num2)

#set operation
f1={"mango","apple","bannana"}
f2={"stra","pipep","pap","apple"}
print(f1|f2)
print(f1 & f2)
print(f1 - f2)
f1.add("hj")
print(f1)
f1.discard("kj")
print(f1)

#tuple,set operation
list=[5,7,8]
s=set(list)
t=tuple(list)
print(s,t)
