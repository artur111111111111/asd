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


def merge_sort(a):
  def merge(left, right):
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
      if left[i] <= right[j]:
        result.append(left[i])
        i += 1
      else:
        result.append(right[j])
        j += 1
    while i < len(left):
      result.append(left[i])
      i += 1
    while j < len(right):
      result.append(right[j])
      j += 1
    return result
  if len(a) <= 1:
    return a
  middle = len(a) // 2
  left = merge_sort(a[:middle])
  right = merge_sort(a[middle:])
  return merge(left, right)


def intersect_conversion_binary_search(a, b):
  b = merge_sort(b)
  r = set()
  for i in a:
    if B(b, i) != -1:
      r.add(i)
  return r


def intersect_conversion_two_pointers(a, b):
  a = merge_sort(a)
  b = merge_sort(b)
  r = []
  i, j = 0, 0
  while i < len(a) and j < len(b):
    if a[i] == b[j]:
      if not r or r[-1] != a[i]:
        r.append(a[i])
      i += 1
      j += 1
    elif a[i] < b[j]:
      i += 1
    else:
      j += 1
  return r


def intersect_conversion_hash_table(a, b):
  b = set(b)
  r = set()
  for i in a:
    if i in b:
      r.add(i)
  return r


def intersect_bruteforce(a, b):
  r = set()
  for i in a:
    for j in b:
      if i == j:
        r.add(i)
        break
  return r


def intersect_conversion_binary_search_with_sorted(a, b):
  b = sorted(b)
  r = set()
  for i in a:
    if B(b, i) != -1:
      r.add(i)
  return r


def intersect_conversion_two_pointers_with_sorted(a, b):
  a = sorted(a)
  b = sorted(b)
  r = []
  i, j = 0, 0
  while i < len(a) and j < len(b):
    if a[i] == b[j]:
      if not r or r[-1] != a[i]:
        r.append(a[i])
      i += 1
      j += 1
    elif a[i] < b[j]:
      i += 1
    else:
      j += 1
  return r


def count_intersect_bruteforce(a, b):
  k = 0
  for i in a:
    for j in b:
      k += 1
      if i == j:
        break
  return k


def count_intersect_conversion_hash_table(a, b):
  b = set(b)
  k = 0
  for i in a:
    if i in b:
      k += 1
  return k


def count_intersect_conversion_two_pointers(a, b):
  a = merge_sort(a)
  b = merge_sort(b)
  r = []
  k = 0
  i, j = 0, 0
  while i < len(a) and j < len(b):
    k += 1
    if a[i] == b[j]:
      if not r or r[-1] != a[i]:
        r.append(a[i])
      i += 1
      j += 1
    elif a[i] < b[j]:
      i += 1
    else:
      j += 1
  return k


def count_B(a, x):
  left = 0
  right = len(a) - 1
  k = 0
  while left <= right:
    k += 1
    middle = (left + right) // 2
    if a[middle] == x:
      return [middle, k]
    elif a[middle] < x:
      left = middle + 1
    else:
      right = middle - 1
  return [-1, k]


def count_intersect_conversion_binary_search(a, b):
  b = merge_sort(b)
  r = set()
  k = 0
  k_binary = 0
  for i in a:
    k += 1
    res = count_B(b, i)
    k_binary += res[1]
    if res[0] != -1:
      r.add(i)
  return [k, k_binary]


def count_intersect_conversion_binary_search_with_sorted(a, b):
  b = sorted(b)
  r = set()
  k = 0
  k_binary = 0
  for i in a:
    k += 1
    res = count_B(b, i)
    k_binary += res[1]
    if res[0] != -1:
      r.add(i)
  return [k, k_binary]


def count_intersect_conversion_two_pointers_with_sorted(a, b):
  a = sorted(a)
  b = sorted(b)
  r = []
  k = 0
  i, j = 0, 0
  while i < len(a) and j < len(b):
    k += 1
    if a[i] == b[j]:
      if not r or r[-1] != a[i]:
        r.append(a[i])
      i += 1
      j += 1
    elif a[i] < b[j]:
      i += 1
    else:
      j += 1
  return k
