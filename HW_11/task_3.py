
def is_repeated_pattern(s: str) -> bool:
    '''
    Check if the string consists of a repeated substring pattern.
    '''
    n = len(s)

    for i in range(1, n // 2 + 1):
        part = s[:i]
        if n % i == 0:
            if part * (n // i) == s:
                return True
    return False

#->
def is_repeated_pattern_2(s: str) -> bool:

    # if it appears inside (s+s) without the first and last characters, that it is repeated.
    return (s + s)[1:-1].find(s) != -1

test1 = "abc"
print("Test 1:")
print(is_repeated_pattern(test1))     # expected output: False
print(is_repeated_pattern_2(test1))   # expected output: False

test2 = "1212"
print("Test 2:")
print(is_repeated_pattern(test2))     # expected output: True
print(is_repeated_pattern_2(test2))   # expected output: True

test3 = "alaala"
print("Test 3:")
print(is_repeated_pattern(test3))     # expected output: True
print(is_repeated_pattern_2(test3))   # expected output: True

test4 = "alaal"
print("Test 4:")
print(is_repeated_pattern(test4))     # expected output: False
print(is_repeated_pattern_2(test4))   # expected output: False

test5 = "zzzzz"
print("Test 5:")
print(is_repeated_pattern(test5))     # expected output: True
print(is_repeated_pattern_2(test5))   # expected output: True