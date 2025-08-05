def fib_recur(n):
    '''
    fibonacci sequence with recursion
    '''
    if not isinstance(n, int) or n < 0:
        raise ValueError("n must be a non-negative integer")
    
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fib_recur(n-1) + fib_recur(n-2)

for i in range(0, 11):
    print(f"{i} - {fib_recur(i)}")


def fib(n):
    '''
    fibonacci sequence with print - no list
    '''

    a, b = 0, 1
    for _ in range(n):
        print(a, end=", ")
        a, b = b, a + b

fib(10)

def fib_1(count):
    '''
    fibonacci sequence
    '''
    result = []
    a, b = 1, 1
    for _ in range(count):
        result.append(a)
        a, b = b, a + b
    return result


for n in fib_1(10):
    print(n)

def fib_2(n):
    '''
    fibonacci sequence
    '''
    a, b = 1, 1
    for _ in range(n):
        yield a
        a, b = b, a + b
