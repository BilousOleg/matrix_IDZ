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

    if self.rows == 1 and self.cols == 1:
      return self.__matrix[0]
    elif self.rows == 2 and self.cols == 2:
      return self.__matrix[0] * self.__matrix[3] - self.__matrix[1] * self.__matrix[2]
    else:
      

  # ----- Other -----
  def __str__(self):
    result = []

    for i in range(self.__rows):
      row = self.__matrix[i * self.__cols:(i + 1) * self.__cols]
      result.append(str(row))

    return "\n".join(result)

