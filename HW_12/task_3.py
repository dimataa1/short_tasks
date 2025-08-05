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

    def _to_indices(self, selector):
        if isinstance(selector, slice):
            start = selector.start or 0
            stop = selector.stop
            step = selector.step or 1
            return list(range(start, stop, step))
        elif isinstance(selector, range):
            return list(selector)
        elif isinstance(selector, (list, tuple)):
            if len(selector) == 2:
                start, stop = selector
                return list(range(start, stop + 1))
            else:
                return list(selector)
        else:
            raise TypeError("Unsupported selector type - not a list, tuple, slice or range")

    def subMatrix(self, columns, rows):
        cols_indices = self._to_indices(columns)
        rows_indices = self._to_indices(rows)

        new_cols = len(cols_indices)
        new_rows = len(rows_indices)
        result = Matrix(new_cols, new_rows)

        for new_y, old_y in enumerate(rows_indices):
            for new_x, old_x in enumerate(cols_indices):
                result.set(new_x, new_y, self.get(old_x, old_y))

        return result
    
    
    def __getitem__(self, key):
        x, y = key
        if not (0 <= x < self.cols and 0 <= y < self.rows):
            raise IndexError("Matrix index out of range")
        return self.data[y][x]

    def __setitem__(self, key, value):
        x, y = key
        if not (0 <= x < self.cols and 0 <= y < self.rows):
            raise IndexError("Matrix index out of range")
        self.data[y][x] = value

    def __str__(self):
        return '\n'.join(' '.join(str(val) for val in row) for row in self.data)
    

m = Matrix(5, 5)
m[4, 1] = 3
print(m[4, 1])  # 3
