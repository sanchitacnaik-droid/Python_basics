#sets
# unordered,noindex
num={2,3,4}
print(type(num))

a={4,5,6,7}
b={4,9,5,7}
print(a | b) #union
print(a & b) #intersection
print(a-b)  #difference

s={8,9,5}
s.add(7)
print(s)
s.remove(5)
print(s)
s.discard(9)
print(s)
s.pop()
print(s)