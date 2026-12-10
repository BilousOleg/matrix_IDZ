from typing import Iterable

class Matrix:
  def __init__(self, iterable: Iterable, rows: int, cols: int):
    self.__matrix = list(iterable)

    self.__validate_dimensions(rows, cols)

    self.__rows = rows
    self.__cols = cols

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

