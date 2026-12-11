from __future__ import annotations
from typing import Iterable
from types import NotImplementedType

class Matrix:
  def __init__(self, iterable: Iterable, rows: int, cols: int):
    self.__matrix = list(iterable)

    self.__validate_dimensions(rows, cols)

    self.__rows = rows
    self.__cols = cols

  # ----- Initialization logic -----
  def __validate_dimensions(self, rows: int, cols: int):
    if not isinstance(rows, int) or isinstance(rows, bool) or rows < 1:
      raise ValueError("Rows count must be a positive integer")

    if not isinstance(cols, int) or isinstance(cols, bool) or cols < 1:
      raise ValueError("Columns count must be a positive integer")

    if len(self.__matrix) != rows * cols:
      raise ValueError("Matrix dimensions do not match the number of elements")

  @property
  def rows(self) -> int:
    return self.__rows

  @property
  def cols(self) -> int:
    return self.__cols

  # ----- Mathematical logic -----
  def __add__(self, other: Matrix) -> Matrix | NotImplementedType:
    if not isinstance(other, Matrix):
      return NotImplemented

    if self.rows != other.rows or self.cols != other.cols:
      raise ValueError("Matrices must have the same dimensions")

    result = [
      self.__matrix[i] + other.__matrix[i]
      for i in range(len(self.__matrix))
    ]

    return Matrix(result, self.rows, self.cols)

  def __multiply_by_scalar(self, scalar: int | float) -> Matrix:
    result = [
      element * scalar
      for element in self.__matrix
    ]

    return Matrix(result, self.rows, self.cols)

  def __mul__(
    self,
    other: Matrix | int | float
  ) -> Matrix | NotImplementedType:
    if isinstance(other, (int, float)):
      return self.__multiply_by_scalar(other)

    if not isinstance(other, Matrix):
      return NotImplemented

    if self.cols != other.rows:
      raise ValueError(
        "Number of columns in the first matrix must equal "
        "number of rows in the second matrix"
      )

    result = []

    for i in range(self.rows):
      for j in range(other.cols):
        element = sum(
          self.__matrix[i * self.cols + k] *
          other.__matrix[k * other.cols + j]
          for k in range(self.cols)
        )

        result.append(element)

    return Matrix(result, self.rows, other.cols)

  def __rmul__(
    self,
    other: int | float
  ) -> Matrix | NotImplementedType:
    if not isinstance(other, (int, float)):
      return NotImplemented

    return self.__multiply_by_scalar(other)

  def get_determinant(self) -> int | float:
    if self.rows != self.cols:
      raise ValueError("Determinant is defined only for square matrices")

    n = self.rows

    if n == 1:
      return self.__matrix[0]

    if n == 2:
      return (
        self.__matrix[0] * self.__matrix[3]
        - self.__matrix[1] * self.__matrix[2]
      )

    matrix = self.__matrix.copy()
    determinant = 1

    for col in range(n):
      pivot_row = next(
        (row for row in range(col, n)
          if matrix[row * n + col] != 0),
        None
      )

      if pivot_row is None:
        return 0

      if pivot_row != col:
        for j in range(n):
          i1 = col * n + j
          i2 = pivot_row * n + j

          matrix[i1], matrix[i2] = matrix[i2], matrix[i1]

        determinant *= -1

      pivot = matrix[col * n + col]
      determinant *= pivot

      for row in range(col + 1, n):
        factor = matrix[row * n + col] / pivot

        for j in range(col + 1, n):
          matrix[row * n + j] -= (
            factor * matrix[col * n + j]
          )

        matrix[row * n + col] = 0

    return determinant
  
  def transpose(self) -> Matrix:
    result = []

    for i in range(self.cols):
      for j in range(self.rows):
        result.append(self.__matrix[j * self.cols + i])

    return Matrix(result, self.cols, self.rows)

  def get_inverse(self) -> Matrix:
    if self.rows != self.cols:
      raise ValueError("Inverse matrix requires a square matrix")

    n = self.rows

    matrix = []

    for i in range(n):
      row = []

      for j in range(n):
        row.append(self.__matrix[i * n + j])

      for j in range(n):
        row.append(1 if i == j else 0)

      matrix.append(row)

    for col in range(n):
      pivot_row = next(
        (row for row in range(col, n) if matrix[row][col] != 0),
        None
      )

      if pivot_row is None:
        raise ValueError("Inverse matrix does not exist")

      matrix[col], matrix[pivot_row] = matrix[pivot_row], matrix[col]

      pivot = matrix[col][col]

      matrix[col] = [
        element / pivot
        for element in matrix[col]
      ]

      for row in range(n):
        if row == col:
          continue

        factor = matrix[row][col]

        matrix[row] = [
          matrix[row][j] - factor * matrix[col][j]
          for j in range(2 * n)
        ]

    result = [
      matrix[i][j]
      for i in range(n)
      for j in range(n, 2 * n)
    ]

    return Matrix(result, n, n)

  # ----- Other -----
  def __str__(self):
    result = []

    for i in range(self.rows):
      row = self.__matrix[
        i * self.cols:(i + 1) * self.cols
      ]

      result.append(str([round(x, 3) for x in row]))

    return "\n".join(result)
