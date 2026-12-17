def B(a, x):
  left = 0
  right = len(a) - 1
  while left <= right:
    middle = (left + right) // 2
    if a[middle] == x:
      return middle
    elif a[middle] < x:
      left = middle + 1
    else:
      right = middle - 1
  return -1
