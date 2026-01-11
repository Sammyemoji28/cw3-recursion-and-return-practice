

def exponent(base, power):
    if power == 0:
        return 1
    else:
        num = base * exponent(base, power - 1)
        return num
    
result = exponent(100,100)
print(result)