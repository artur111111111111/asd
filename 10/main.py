def Q(a):
  if len(a) <= 1:
    return a
  return Q([n for n in a if n < a[0]]) + [n for n in a if n == a[0]] + Q([n for n in a if n > a[0]])


def is_sorted(a):
  return min([a[i - 1] <= a[i] for i in range(1, len(a))])
