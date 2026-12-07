numbers = [10,20,30,40,50]
data = [10, "Deva", True, 2.20]
print(numbers)

print(numbers[1])
print(len(numbers))
print(numbers[len(numbers)-1])
print(numbers[-2])

numbers[1]= 15
print(numbers)

numbers.append(60)
print(numbers)

numbers.insert(2, 20)
print(numbers)

numbers.remove(60)
print(numbers)

numbers.pop()
print(numbers)

num = [4,2,10,9,6,12,8,2]

num.sort()
print(num)

num.sort(reverse=True)
print(num)

print(num.index(12))

del num[2:4]
print(num)

print(30 in numbers)

lst1 = [1,2,3]
lst2 = [4,5,6]
lst3 = lst1+lst2
print(lst3)

print(num.count(2))

numbers.extend([80,90,100])
print(numbers)