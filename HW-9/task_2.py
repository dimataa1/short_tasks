def reverse_gen(lst):
    '''
    iterates a list from the last index
    '''
    index = len(lst) - 1
    while index >= 0:
        yield lst[index]
        index -= 1

lst = [1, 2, 3]
gen = reverse_gen(lst)

for i in gen:
    print(i)


class ReverseListIterator:
    '''
    iterates a list from the last index
    '''
    def __init__(self, data):
        self.data = data
        self.index = len(data)

    def __iter__(self):
        return self

    def __next__(self):
        if self.index == 0:
            raise StopIteration
        self.index -= 1
        return self.data[self.index]


lst = [1, 2, 3]
gen = ReverseListIterator(lst)

for i in gen:
    print(i)
