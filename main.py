from structures import Matrix

matrix1 = Matrix([1, 2, 3, 4], 2, 2)

print(matrix1.rows, matrix1.cols)

print("Matrix1:")
print(matrix1)

matrix2 = Matrix([3, 4, 5, 6], 2, 2)

print("Matrix2:")
print(matrix2)

print("Matrices sum test:")
print(matrix1 + matrix2)

print("Matrix and number product test:")
print(matrix1 * 3)

print("Matrices product:")
print(matrix1 * matrix2)

matrix3 = Matrix([3, 4, 5, 6, 7, 8], 3, 2)

print("Matrices product (different dimensions):")
print(matrix3 * matrix1)

print("Should raise exception:")
try:
  matrix1 * matrix3
except ValueError as e:
  print(e)

