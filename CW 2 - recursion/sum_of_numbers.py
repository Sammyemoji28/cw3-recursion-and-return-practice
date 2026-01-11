
num = int(input("Till what number do you want to calculate to? "))

def sum(number):
    if number == 0:
        return 0
    else:
        n = number + sum(number - 1)
        print(f"sum of {number} is {n}")
        return n
    
result = sum(num)
print(f"the final answer is {result}")