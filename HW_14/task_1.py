import data

m = data.Matrix(12, 5, 0, dtype=data.ushort)
m.set(1, 1, 42)
print(m.get(1, 1)) # expected output -> 42
print(m)
