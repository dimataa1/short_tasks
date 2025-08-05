def remove_char_at_pos(s: str, pos: int) -> str:
    result = ""
    index = 0
    for char in s:
        if index != pos:
            result += char
        index += 1
    return result

print(remove_char_at_pos("alabala", 2))  # expected output: "albala"

def remove_char_at_pos_2(s: str, pos: int) -> str:
    part_1 = ''
    part_2 = ''

    #result = ''

    for i in range(0, pos ):
        part_1 += s[i]
        #result += s[i]

    for i in range(pos + 1, len(s)):
        part_2 += s[i]
        #result += s[i]

    result = part_1 + part_2

    return result

print(remove_char_at_pos_2("alabala", 2))  # expected output: "albala"