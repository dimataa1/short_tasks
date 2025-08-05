from array import array
import numpy as np

ushort = np.uint16
short = np.int16
uint = np.uint32
int32 = np.int32
float32 = np.float32
float64 = np.float64

TYPE_MAP = {
    ushort: 'H',   # unsigned short
    short: 'h',    # short
    uint: 'I',     # unsigned int
    int32: 'i',    # int
    float32: 'f',  # float
    float64: 'd',  # double
}

class Matrix:
    '''
    2D matrix with type support via numpy-compatible dtype.
    Only dtypes that are valid in both array and numpy are allowed.
    '''
    def __init__(self, cols, rows, default_value=0, dtype=ushort):
        if not isinstance(cols, int) or not isinstance(rows, int) or cols <= 0 or rows <= 0:
            raise ValueError("rows and cols must be positive integers")
        if dtype not in TYPE_MAP:
            raise TypeError(f"Unsupported dtype: {dtype}. Use one of: {list(TYPE_MAP.keys())}")

        self.cols = cols
        self.rows = rows
        self.dtype = dtype
        self.typecode = TYPE_MAP[dtype]
        self.data = [array(self.typecode, [default_value] * cols) for _ in range(rows)]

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

