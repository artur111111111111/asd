def Q(a, x):
  a += [x]
  i = 0
  while a[i] != x:
    i += 1
  a.pop()
  return -1 if i == len(a) else i


def B(a, x):
  left = 0
  right = len(a) - 1
  while left <= right:
    middle = (left + right) // 2
    if a[middle] == x:
      if middle == 0 or middle != 0 and a[middle - 1] != x:
        return middle
      right = middle - 1
    elif a[middle] < x:
      left = middle + 1
    else:
      right = middle - 1
  return -1
