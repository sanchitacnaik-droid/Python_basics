#loop [while,for]
#while loop

con="green"
i=0
while con and i<=10:
    print(f"try{i}")
    i+=1

con="green"
i=0
while con:
    print(f"try{i}")
    i+=1
    if i>10:
        break

#even number print
call="t"
i=0
while call:
    if i%2!=0:
        i+=1
        continue          #next iteration not run 
    print(f"try{i}")
    i+=1
    if i>10:
        break             #while loop cut

#nested while
i=0
while i<=10:
    x=0
    while x<i:
        print("sanchi",end=" ")
        x+=1
    print("")
    i+=1

name="sanchi"
chance=1
while chance<=3:
    name=input(f"correct name {chance}: ")
    chance+=1
    if name=="sanchi":
        print("correct")
        break
    else:
        print("wrong")

#HW
count=10
i=1
while count:
    print(f"{i}")
    i+=1
    if i>=11:
        break

num=20
i=0
while num:
    if i%2==0:
        i+=1
        continue
    print(f"{i}")
    i+=1
    if i>=20:
        break

seats=8
i=1
while seats:
    print(f"seat booked: {i}")
    seats=seats-1
    print(f"remaing seats: {seats}")
    i+=1
print("all seats booked")

i=10
while i:
    print(f"{i}")
    i-=1
print("happy new yr")