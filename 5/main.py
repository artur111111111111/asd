def Q(a, x):
  a += [x]
  i = 0
  while a[i] != x:
    i += 1
  a.pop()
  return -1 if i == len(a) else i
