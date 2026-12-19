# Module 6 - Python Functions
# Part 10 - Recursion


# Example 1: Countdown using Recursion

def countdown(n):
    if n == 0:
        print("Done")
        return

    print(n)
    countdown(n - 1)


countdown(5)


# Example 2: Factorial using Recursion

def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


print("Factorial:", factorial(5))


# Example 3: Print numbers from 1 to 5 using Recursion

def print_numbers(n):
    if n > 5:
        return

    print(n)
    print_numbers(n + 1)


print_numbers(1)