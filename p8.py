#decision making[if,else,elif]
money=80
hack=True
if money>190 and hack:
    print("yesss")
elif money<50:
    print("pink")
elif money<10:
    print("green")
else:
    print("no")

#nested
color="red"
if color=="white":
    print("a")
elif color=="red":
    if color=="green":
        print("b")
    else:
        print("j")
else:
    if color=="kin":
        print("d")
    elif color=="red":
        print("k")
    else :
        print("i")

#HW
bus=55
if bus<5:
    print("free")
elif bus>=60:
    print("senior citizen")
else:
    print("full prize")

time=int(input("enter a time: "))
if time==8:
    print("breakfast")
elif time==1:
    print("lunch")
elif time=="8":
    print("dinner")
else:
    print("not meat")

member=int(input("age: "))
if member==18:
    print("stud")
elif member==60:
    print("sen")
else:
    print("reg")








