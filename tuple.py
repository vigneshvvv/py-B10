num = (10,20,30,40,50,10)

print(num[1])
print(num[-1])

# num[1] = 30

print(num.count(10))

print(num.index(40))


print(len(num))

print(max(num))

print(min(num))

print(sum(num))

result = sorted(num)
print(result)

# result = sorted(num, reverse=True)
# print(result)

result = list(result)
print(result)
result[1] = 15
result = tuple(result)
print(result)