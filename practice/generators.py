def creator():
    i = 1
    while i <= 200:
        yield i
        i += 1
print(creator())      # Prints the generator object

numbers = creator()

# print(next(numbers))
# print(next(numbers))
# print(next(numbers))
print(list(numbers))
def generate_numbers():
    number = 1

    while number <= 200:
        yield number
        number += 1
generator = generate_numbers()

print("First Number :", next(generator))
print("Second Number:", next(generator))
print("Third Number :", next(generator))
print("Fourth Number:", next(generator))
print("Fifth Number :", next(generator))