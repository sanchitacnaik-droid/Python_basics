for i in range(1,31):  
    print(f"3x{i}={3*i}")

for i in range(1,10):
    print(f"{i}+1={i+0}")

total=0
for i in range(1,11):
    total=total+i
print(total)

name=input("your name: ")
for i in name:
    print (i)


vowels="aeiou"
s="this is a sanchita"
count=0
for i in s:
    if i in vowels:
        count+=1
print(count)