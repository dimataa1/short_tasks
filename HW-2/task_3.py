def caesar_cipher(text, n):
    """
    This method is known as the Caesar cipher, a famous and simple encryption technique used by Julius 
    Caesar to protect military messages by shifting letters in the alphabet.
    Encrypts the given string by shifting each lowercase letter by n positions.
    """

    result = ""

    for char in text:
        if 'a' <= char <= 'z':

            shifted = (ord(char) - ord('a') + n) % 26 # take the unicode code point 
            result += chr(ord('a') + shifted) # transform it into a letter again
        else:
            result += char

    return result

print(caesar_cipher("abc", 1))   # expected output: "bcd"
print(caesar_cipher("abc", 3))   # expected output: "def"
print(caesar_cipher("zab", 2))   # expected output: "bcd"`