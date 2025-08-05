def remove_chars(s: str, *chars) -> str:
    '''
    Removes all given chars in the given string
    '''
    result = ""
    for i in range(len(s)):
        for j in range(len(chars)):
            if s[i] == chars[j]:
                break
        else:
            result += s[i]
    return result


print(remove_chars("alabala", 'a', 'b'))  # expected output: "ll"

def remove_chars_1(s: str, *chars) -> str:
    to_remove = {c for c in chars}  # convert to set for O(1) lookups
    result = ""

    for ch in s:
        if ch not in to_remove:
            result += ch

    return result

print(remove_chars_1("alabala", 'a', 'b'))  # expected output: "ll"
print(remove_chars_1("hello world", 'l', 'o'))  # Output: "he wrd"
