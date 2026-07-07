# # for loop
for i in range(5):
    print("Hello")


#     # while loop
i = 1

while i <= 5:
    print(i)
    i += 1


#     # break statement
for i in range(10):
       if i == 5:
          break
       print(i)

#     # continue statement

for i in range(6):
        if i == 3:
            continue
        print(i)


   


# # example
numbers = [10, 20, 30, 40]

total = 0

for num in numbers:
    total += num

print("Total:", total)


# range
# range(start, stop, step)

print(list(range(5)))
print(range(5))

for i in range(0, 11, 2):
    print(i)