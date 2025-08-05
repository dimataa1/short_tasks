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
        subMatrix(columns: range, rows: range): Return a new Matrix with elements from given column and row ranges.
    '''

    def __init__(self, cols, rows, default_value=0):
        self.cols = cols
        self.rows = rows
        self.data = [[default_value for _ in range(cols)] for _ in range(rows)]

    def set(self, x, y, value):
        self.data[y][x] = value

    def get(self, x, y):
        return self.data[y][x]

    def subMatrix(self, columns, rows):
        new_cols = len(columns)
        new_rows = len(rows)
        result = Matrix(new_cols, new_rows)

        for new_y, old_y in enumerate(rows):
            for new_x, old_x in enumerate(columns):
                result.set(new_x, new_y, self.get(old_x, old_y))
        return result
    
        '''
        new_y = 0
        for old_y in rows:
            new_x = 0
            for old_x in columns:
                value = self.get(old_x, old_y)
                result.set(new_x, new_y, value)
                new_x += 1
            new_y += 1
        return result
        '''

    def __str__(self):
        return '\n'.join(' '.join(str(val) for val in row) for row in self.data)


m = Matrix(4, 4)
for i in range(4): 
    m.set(i, i, i + 1)

print("Original Matrix:")
print(m)

cols = range(1, 3) 
rows = range(2, 4)

m2 = m.subMatrix(cols, rows)

print("\nSubmatrix:")
print(m2)