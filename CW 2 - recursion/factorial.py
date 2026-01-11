
num = int(input("Enter a number to calculate: "))

def factorial(n):
    # - always put the condition to stop the loop first
    if n <= 1:
        print("recursion breaks")
        return 1
    else:
        print(f"factorial of {n}")
        subVal = factorial(n - 1)
        result = subVal * n 
        print(result)
        return result

factorialVal = factorial(num)

