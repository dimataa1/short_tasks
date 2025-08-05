from classes import Matrix

class Matrix_range(Matrix):
    def __add__(self, k):
        if not isinstance(k, (int, float)):
            return NotImplemented
        out = Matrix(self.cols, self.rows)
        for y in range(self.rows):
            for x in range(self.cols):
                out.data[y][x] = self.data[y][x] + k
        return out

    def __radd__(self, k):           # k + m
        return self.__add__(k)

    def __sub__(self, k):            # m - k
        if not isinstance(k, (int, float)):
            return NotImplemented
        out = Matrix(self.cols, self.rows)
        for y in range(self.rows):
            for x in range(self.cols):
                out.data[y][x] = self.data[y][x] - k
        return out

    def __rsub__(self, k):           # k - m
        if not isinstance(k, (int, float)):
            return NotImplemented
        out = Matrix(self.cols, self.rows)
        for y in range(self.rows):
            for x in range(self.cols):
                out.data[y][x] = k - self.data[y][x]
        return out

    def __mul__(self, k):            # m * k
        if not isinstance(k, (int, float)):
            return NotImplemented
        out = Matrix(self.cols, self.rows)
        for y in range(self.rows):
            for x in range(self.cols):
                out.data[y][x] = self.data[y][x] * k
        return out

    def __rmul__(self, k):           # k * m
        return self.__mul__(k)

    def __truediv__(self, k):        # m / k
        if not isinstance(k, (int, float)):
            return NotImplemented
        if k == 0:
            raise ZeroDivisionError("division by zero")
        out = Matrix(self.cols, self.rows)
        for y in range(self.rows):
            for x in range(self.cols):
                out.data[y][x] = self.data[y][x] / k
        return out
    
m = Matrix_range(2, 2, 3)

m1 = m + 2
print(m1)
# 5 5
# 5 5

m2 = 3 * m
print(m2)
# 9 9