def fizz_buzz():
    fizz = buzz = fizzbuzz = numbers = 0
    for num in range(1, 51):
        if num % 3 == 0 and num % 5 == 0:
            print("FizzBuzz")
            fizzbuzz += 1
        elif num % 3 == 0:
            print("Fizz")
            fizz += 1
        elif num % 5 == 0:
            print("Buzz")
            buzz += 1
        else:
            print(num)
            numbers += 1
    return fizz, buzz, fizzbuzz, numbers

print(fizz_buzz())
