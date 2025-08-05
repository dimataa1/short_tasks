def indexOf(s1, s2, fromIndex=0):
    '''
    Returns the first index of s1 where s2 contains, starting from `fromIndex`.
    If not found, returns -1.
    '''

    if not isinstance(s1, str) or not isinstance(s2, str):
        raise ValueError("Both arguments must be strings")

    if fromIndex < 0: # other logic could be implemented
        fromIndex = 0

    s1_len = len(s1)
    s2_len = len(s2)

    if (s1_len < s2_len):
        raise ValueError("")

    if s2_len == 0:
        return fromIndex if fromIndex <= s1_len else -1

    for i in range(fromIndex, s1_len - s2_len + 1):
        if s1[i:i + s2_len] == s2:
            return i

    return -1

print(indexOf("ala bala", "la"))         #expected output: → 1
print(indexOf("github", "hub"))          #expected output: → 3
print(indexOf("microsoft", "google"))    #expected output: → -1
print(indexOf("githubhub", "hub", 4))    #expected output: → 6
print(indexOf("abc", ""))                #expected output: → 0


def find_func(s1, s2, fromIndex=0):
    if not isinstance(s1, str) or not isinstance(s2, str):
        raise ValueError("Both arguments must be strings")

    return s1.find(s2, fromIndex)

print(find_func("ala bala", "la"))         #expected output: → 1
print(find_func("github", "hub"))          #expected output: → 3
print(find_func("microsoft", "google"))    #expected output:→ -1
print(find_func("githubhub", "hub", 4))    #expected output: → 6
