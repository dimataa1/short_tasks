#For this task, I'll present two approaches to the problem — one approach uses more built-in functions, 
# while the other focuses on the underlying logic.


def common_characters_using_set(str1, str2):

    """
    This method uses sets to find unique characters in each string,
    then returns a string containing characters that appear in both strings.
    """

    unique_in_first = set(str1)
    unique_in_second = set(str2)

    common_elements = unique_in_first & unique_in_second

    return ''.join(common_elements)


print(common_characters_using_set("abc", "def")) #expected output -> ''
print(common_characters_using_set("abc", "cde")) #expected output -> 'c'
print(common_characters_using_set("abc", "dafc")) #expected output -> 'ac'
print(common_characters_using_set("abca", "deaf")) #expected output -> 'a'



def common_characters_using_list(str1, str2):
    
    """
    This method iterates over the first string and collects unique characters
    that also appear in the second string, preserving order and avoiding duplicates.
    """

    common_elements = []

    for el in str1:
        if (el in str2 and el not in common_elements):
            common_elements.append(el)

    return ''.join(common_elements)


print(common_characters_using_list("abc", "def")) #expected output -> ''
print(common_characters_using_list("abc", "cde")) #expected output -> 'c'
print(common_characters_using_list("abc", "dafc")) #expected output -> 'ac'
print(common_characters_using_list("abca", "deaf")) #expected output -> 'a'