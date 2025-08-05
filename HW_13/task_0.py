def my_range(start, stop=None, step=1):
    '''
    Implement self-made for loop logic
    '''
    for arg in (start, stop, step):
            if arg is not None and not isinstance(arg, int):
                raise TypeError("my_range() arguments must be integers")
    
    if stop is None:
        stop = start
        start = 0

    if step == 0:
        raise ValueError("step must not be zero")

    numbers = []
    if step > 0:
        i = start
        while i < stop:
            numbers.append(i)
            i += step
    else:
        i = start
        while i > stop:
            numbers.append(i)
            i += step

    return numbers


for i in my_range(2, 10, 3):
    print(i)


class MyRange:
    def __init__(self, start, stop=None, step=1):
        if stop is None:
            stop = start
            start = 0
        self.start = start
        self.stop = stop
        self.step = step
        self.current = start

    def __iter__(self):
        self.current = self.start  
        return self

    def __next__(self):
        if self.step == 0:
            raise ValueError("step must not be zero")

        if (self.step > 0 and self.current >= self.stop) or (self.step < 0 and self.current <= self.stop):
            raise StopIteration

        val = self.current
        self.current += self.step
        return val

for i in MyRange(2, 10, 3):
    print(i)
