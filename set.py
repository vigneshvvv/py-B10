numbers = {10,20,30,40,10,30}

print(numbers)

numbers.add(20)
print(numbers)

# numbers.remove(50)
# print(numbers)

numbers.discard(50)
print(numbers)

c = numbers.pop()
print(c)
print(numbers)

a = {1,2,3,4}
b = {3,4,5,6}

# a = a.union(b)
print(a.union(b))

print(a.intersection(b))

print(a.difference(b))

print(a.symmetric_difference(b))

print(2 in a)

a.clear()

d = {}
e = set()