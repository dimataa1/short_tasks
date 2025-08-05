import re

def compare_strings(str1: str, str2: str) -> bool:

    s1 = str1.strip()
    s2 = str2.strip()

    s1 = re.sub(r'\s+', '', s1)
    s2 = re.sub(r'\s+', '', s2)

    
    return s1.lower() == s2.lower()

print(compare_strings("  abc  ", "abc"))       # expected output -> True
print(compare_strings("ABC", "abc"))           # expected output -> True
print(compare_strings(" ala   bala", "ala bala")) # expected output -> True
print(compare_strings(" ала bala  ", "alabala"))  # expected output -> False


def compare_strings_2(s1: str, s2: str) -> bool:
    normalize = lambda s: ''.join(s.lower().split())

    return normalize(s1) == normalize(s2)

print(compare_strings_2("  abc  ", "abc"))         # True
print(compare_strings_2("ABC", "abc"))             # True
print(compare_strings_2(" ala   bala", "ala bala"))# True
print(compare_strings_2(" ала bala  ", "alabala")) # False


def compare_strings_2(s1: str, s2: str) -> bool:

    s1_elements = ''.join(s1.strip().split())
    s2_elements = ''.join(s2.strip().split())

    if len(s1_elements) != len(s2_elements):
        return False

    for i in range(len(s1_elements)):

        #ord('a') - ord('A') == 32
        first = ord(s1_elements[i])
        second = ord(s2_elements[i])
        
        if first != second and abs(first - second) != 32:
            return False
    
    return True

print(compare_strings_2("  abc  ", "abc"))         # True
print(compare_strings_2("ABC", "abc"))             # True
print(compare_strings_2(" ala   bala", "ala bala"))# True
print(compare_strings_2(" ала bala  ", "alabala")) # False
