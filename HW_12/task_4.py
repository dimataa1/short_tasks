from classes import Matrix

class Matrix_slice(Matrix):
    def __getitem__(self, key):
        # Case: m[1] -> row as list
        if isinstance(key, int):
            return list(self.data[key])

        rows_sel, cols_sel = key  # unpack m[rows_sel, cols_sel]

        # Case: m[..., c] or m[r, ...] → slice
        if rows_sel is Ellipsis:
            rows_sel = slice(None)
        if cols_sel is Ellipsis:
            cols_sel = slice(None)

        # Case: m[r, c] -> single element
        if isinstance(rows_sel, int) and isinstance(cols_sel, int):
            return self.data[rows_sel][cols_sel]

        # Case: m[:, c] -> full column as list
        if isinstance(rows_sel, slice) and isinstance(cols_sel, int):
            start, stop, step = rows_sel.indices(self.rows)
            col = []
            for r in range(start, stop, step):
                col.append(self.data[r][cols_sel])
            return col

        # For all other cases, build a submatrix
        # Get list of selected rows
        if isinstance(rows_sel, int):
            rows_idx = [rows_sel]
        else:  # slice
            a, b, s = rows_sel.indices(self.rows)
            rows_idx = []
            for r in range(a, b, s):
                rows_idx.append(r)

        # Get list of selected columns
        if isinstance(cols_sel, int):
            cols_idx = [cols_sel]
        else:  # slice
            a, b, s = cols_sel.indices(self.cols)
            cols_idx = []
            for c in range(a, b, s):
                cols_idx.append(c)

        # Case: m[r1:r2, c1:c2] -> return submatrix
        sub = Matrix(len(cols_idx), len(rows_idx))
        ny = 0
        for r in rows_idx:
            nx = 0
            for c in cols_idx:
                sub.data[ny][nx] = self.data[r][c]
                nx += 1
            ny += 1
        return sub

m = Matrix_slice(5, 5)

v = 0
for y in range(m.rows):
    for x in range(m.cols):
        m.data[y][x] = v
        v += 1

print(m[1])        # връща ред с индекс 1 като списък
print(m[:, 3])     # връща колона с индекс 3 като списък
print(m[1:3, 2:4]) # връща под-матрица с указаните индекси
print(m[..., 2:4]) # връща под-матрица която съдържа всички редове, а колоните са в указания диапазон
print(m[2:4, :])   # връща под-матрица която съдържа редове в указания диапазон и всички колони
