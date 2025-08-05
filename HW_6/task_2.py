def apply_backspace_string(s: str) -> str:
    '''
    Takes a string which contains of letters or #
    If # remove the prev element
    '''

    if not isinstance(s, str):
        raise ValueError("Input must be a string")

    for char in s:
        if not (char.isalpha() or char == '#'):
            raise ValueError("String must contain only letters and '#'")

    first = next((e for e in s if e != '#'), None)
    if first is None:
        return ""  # No characters other than '#'

    result = first
    start_index = s.index(first) + 1  # start processing after the first non-#

    for char in s[start_index:]: #start from the first none # and continue from there 
        if char == '#':
            if result:
                result = result[:-1]
        else:
            result += char

    return result

print(apply_backspace_string("abc#"))      # expected output: "ab"
print(apply_backspace_string("a#bc"))      # expected outpu: "bc"
print(apply_backspace_string("abc##"))     # expected outpu: "a"
print(apply_backspace_string("a##bc"))     # expected outpu: "bc"
print(apply_backspace_string("###abc"))    # expected outpu: "abc"


def string_deletions(s):

    if not isinstance(s, str):
        raise ValueError("Input must be a string")

    for char in s:
        if not (char.isalpha() or char == '#'):
            raise ValueError("String must contain only letters and '#'")
        
    result = []

    for char in s:
        if char == '#':
            if result:
                result.pop()  #remove the last added item 
        else:
            result.append(char)

    return ''.join(result)

print(string_deletions("abc#"))     #expected output -> "ab"
print(string_deletions("a#bc"))     #expected output -> "bc"
print(string_deletions("abc##"))    #expected output -> "a"
print(string_deletions("a##bc"))    #expected output -> "bc"


def apply_deletions_reverse(s):

    if not isinstance(s, str):
        raise ValueError("Input must be a string")
    for c in s:
        if not (c.isalpha() or c == '#'):
            raise ValueError("String must contain only letters and '#'")

    result = []
    skip = 0

    for i in range(len(s) - 1, -1, -1):  # from the last index
        if s[i] == '#':
            skip += 1
        elif skip > 0:
            skip -= 1
        else:
            result.append(s[i])

    return ''.join(reversed(result))

print(apply_deletions_reverse("abc#"))     #expected output -> "ab"
print(apply_deletions_reverse("a#bc"))     #expected output -> "bc"