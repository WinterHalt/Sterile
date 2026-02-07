def add(a : int, b : int):
  """
  additional

  >>> print(add(5, 4))
  9

  >>> print(add(0, 109))
  109
  """
  return a + b

if __name__ == "__main__":
  import doctest
  doctest.testmod()
