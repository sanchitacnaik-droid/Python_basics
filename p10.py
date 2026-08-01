#for loop
city=("bng","mys")
for c in city:
    print(c)

for i in range(1,6,3):
    print(i)

name="sanchi"
for i in name:
    print(i,end=" ")

name="sanchita"
for index,i in enumerate(name):
    print(i*int(index+1))
    print(f"{i} is in {index}") 

#break,continue(if,else)
name="sanchita"
for i in name:
    print(i)
    if i=="c":
        break
print(" ")
name="sanchita"
for i in name:
    print(i)
    if i=="c":
        continue

#dictionary
city={"bnh":"skjk","ksn":"skjh","skhn":"ksk"}
for key,value in city.items():
    print(key,value) 

#multiplication
for i in range(1,11):
    print(f"2x{i}={2*i}") 

for i in range(1,11):
    for j in range(1,11):
         print(f"{i}x{j}={i*j}")