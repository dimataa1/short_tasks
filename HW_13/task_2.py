from array import array

class Matrix:
    '''
    2D matrix with type support via array typecode
    '''
    def __init__(self, cols, rows, default_value=0, typecode='i'): # made them int by default
        if not isinstance(cols, int) or not isinstance(rows, int) or cols <= 0 or rows <= 0:
            raise ValueError("rows and cols must be positive integers")
        self.cols = cols
        self.rows = rows
        self.typecode = typecode
        self.data = [array(typecode, [default_value] * cols) for _ in range(rows)]

    def set(self, x, y, value):
        if not (0 <= x < self.cols and 0 <= y < self.rows):
            raise IndexError("Index out of matrix bounds")
        self.data[y][x] = value

    def get(self, x, y):
        if not (0 <= x < self.cols and 0 <= y < self.rows):
            raise IndexError("Index out of matrix bounds")
        return self.data[y][x]

    def __str__(self):
        return '\n'.join(' '.join(str(val) for val in row) for row in self.data)
    
m = Matrix(4, 3, 0, typecode='H')  # 4 колони, 3 реда, тип unsigned short

m.set(1, 1, 42)
print(m.get(1, 1))  # expected output -> 42

print(m)

