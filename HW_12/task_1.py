def for_loop_range(start, stop=None, step=1):
    """
    Returns a self-made for loop logic
    """

    if stop is None:
        stop = start
        start = 0
    if step == 0:
        raise ValueError("step cannot be 0")

    res = []
    el = start
    if step > 0:
        while el < stop:
            res.append(el)
            el += step
    else:
        while el > stop:
            res.append(el)
            el += step
            
    return res

print(for_loop_range(2, 10, 3))   # expected output -> [2, 5, 8]
print(for_loop_range(5))          # expected output -> [0, 1, 2, 3, 4]
print(for_loop_range(10, 2, -3))  # expected output -> [10, 7, 4]


class MyRange:
    def __init__(self, start, stop=None, step=1, _iter=False):
        if stop is None:
            start, stop = 0, start
        if step == 0:
            raise ValueError("step cannot be 0")
        self.start = start
        self.stop = stop
        self.step = step
        self._iter = _iter
        self._cur = start if _iter else None  

    def __iter__(self):
        return MyRange(self.start, self.stop, self.step, _iter=True)

    def __next__(self):
        if not self._iter:
            raise TypeError
        c = self._cur
        if (self.step > 0 and c >= self.stop) or (self.step < 0 and c <= self.stop):
            raise StopIteration
        self._cur = c + self.step
        return c

for i in MyRange(2, 10, 3):
    print(i)    # 2, 5, 8

print(list(MyRange(5)))           # [0, 1, 2, 3, 4]

print(list(MyRange(10, 2, -3)))   # [10, 7, 4]


