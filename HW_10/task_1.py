# other way with file import - from classes import Matrix

class Matrix:
    '''
    A 2D matrix class for storing and accessing numeric values.

    Args:
        cols (int): Number of columns.
        rows (int): Number of rows.
        default_value (number, optional): Initial value for all elements (default is 0).

    Methods:
        set(x, y, value): Set value at column x and row y.
        get(x, y): Get value at column x and row y.
    '''
    def __init__(self, cols, rows, default_value=0):
        self.cols = cols
        self.rows = rows
        self.data = [[default_value for _ in range(cols)] for _ in range(rows)]
        '''
        self.data = []
        for _ in range(rows):
            row = []
            for _ in range(cols):
                row.append(default_value)
            self.data.append(row)
        '''

    def set(self, x, y, value):
        self.data[y][x] = value

    def get(self, x, y):
        return self.data[y][x]

m = Matrix(2, 2, -1)
m.set(0, 1, 15) # asserts 15

v1 = m.get(0, 1)  # 15
v2 = m.get(0, 0)  # -1

print(v1)  # expected output -> 15
print(v2)  # expected output -> -1
