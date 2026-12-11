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

matrix4 = Matrix([1, 2, 3, 4, 5, 6, 7, 8, 9], 3, 3)

print("Matrix determinant:")
print(matrix1.get_determinant())

print("Matrix determinant:")
print(matrix4.get_determinant())

print("Should raise ValueError (non-square):")
try:
  matrix3.get_determinant()
except ValueError as e:
  print(e)

transposed_matrix4 = matrix4.transpose()

print("matrix4:")
print(matrix4)
print("Transposition of matrix4:")
print(transposed_matrix4)

matrix5 = Matrix([3, 2, 3, 4, 5, 6, 7, 8, 10], 3, 3)

print("Inversed matrix:")
print(matrix5.get_inverse())

print("Should raise ValueError (determinant == 0):")
try:
  matrix4.get_inverse()
except ValueError as e:
  print(e)

print("Should raise ValueError (non-square):")
try:
  matrix3.get_inverse()
except ValueError as e:
  print(e)