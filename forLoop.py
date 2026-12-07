# for i in range(5):
#     print(i)

# for i in range(1,5):
#     print(i)

# for i in range(0, 10, 2):
#     print(i)

# for i in range(1, 10, 2):
#     print(i)

# for i in range(10, 0, -1):
#     print(i)

numbers = [10,20,30,40,50,60]

for i in range(len(numbers)):
    # print(numbers[i])
    if numbers[i] == 20:
        print("Number exist")
        # break
        continue
    print(numbers[i])


for a in numbers:
    print(a)