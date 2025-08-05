def common_chars(s1: str, s2: str) -> str:
    '''
    Returns the common elements in two strings
    '''    

    set1 = set(s1)
    set2 = set(s2)

    common = set1.intersection(set2) # or intersection = set1 & set2 
    result = ''.join([ch for ch in s1 if ch in common])

    return result

print(common_chars("abc", "def"))    # expected output: ""
print(common_chars("abc", "cde"))    # expected output: "c"
print(common_chars("abc", "dafc"))   # expected output: "ac"
print(common_chars("abca", "deaf"))  # expected output: "a"
