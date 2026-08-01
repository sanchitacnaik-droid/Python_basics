#list and dictionary with foe loop,list comparsion,dictionary comparsion

'''s=[1,3,5,7]
total=0
for i in s:
    print(i,end=" ")
    total=total+i
    print(" ")
print(total)

#double
l=[1,2,5,7]
dl=[]
for i in l:
    dl.append(i*2)
    print(dl)

#dictionary
stu={"name":"sanchi","class":"six","sub":"sci"}
for i,j in stu.items():  #stu.key()--keys print  ,,,,stu.values()---values print
    print(f"{i}--{j}")

#dictionary with list
name=["sanchi","chiru"]
mark=[80,90]
stu={}
for index,student in enumerate(name):
    stu[student]=mark[index]
print(stu)

name=["sanchi","chiru"]
mark=[80,90]
stu={}
for i in range(len(name)):
    stu[name[i]]=mark[i]
print(stu) 

#list comparsion
#new list=[expression for item in iterable if condition]
l=[1,7,9]
dl=[i*2 for i in l]
print(dl)

l=[x for x in range(1,50)]
dl=[i for i in l]
print(dl)

l=[x for x in range(1,50)]
dl=[i for i in l if i%2==0]
print(dl)

l=["j","k","g"]
dl=[i[1] for i in l]
print(dl)

#dictinry comparsion
name={"key":"jh","value":"yui"}
d={names:len(name) for names in name}
print(d)

city={
    "name":7,
    "class":6,
    "sub":88
}
l={key:value for key,value in city.items() if value>10 }
print(l)

#splitting strings to list
s="this is a student"
l=s.split()
print(l)

s=input("enter a list : ")
print(s.split())

s=input("enter a list : ").split()
l=[int(i) for i in s]
print(l)'''

