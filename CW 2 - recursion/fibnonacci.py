
def fibnonacci(num):
    if num == 0:
        print("returning value (0)")
        return 0
    if num == 1:
        print("returning value (1)")
        return 1
    else:
        n = fibnonacci(num-1) + fibnonacci(num-2)
        print(f"returning spiral {n}")
        return n
    
result = fibnonacci(5)
print(f"final fibnonacci value is: {result}")