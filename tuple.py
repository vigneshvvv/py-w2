t1 = (1,2,3)
print(t1[1])
# t1[1] = 3
print(t1[-1])
print(t1[-2])

t2 = (10,20,30,40,50,60)
print(t2[1:4])

a = (1,2)
b = (3,4)

c = a+b
print(c)

print(50 in t2)
print(70 in t2)

print(len(t2))

# for i in t2:
#     print(i)

print(t2.index(20))

t2 = list(t2)
t2[1] = 15
t2 = tuple(t2)
print(t2)